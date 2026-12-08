"""Read-only HiveFall perception relay. Python standard library only."""
import argparse, base64, json, os, pathlib, queue, subprocess, threading, time

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--output", required=True)
    a = ap.parse_args()
    project = pathlib.Path(a.project).resolve()
    if not (project / "HiveFall.uproject").is_file():
        raise RuntimeError("Wrong project")
    bridge = project / "Plugins/UnrealCodex/Resources/mcp-bridge/index.js"
    out = pathlib.Path(a.output)
    out.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, UNREAL_MCP_URL="http://127.0.0.1:3000")
    p = subprocess.Popen(["node", str(bridge)], cwd=project, env=env,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         text=True, encoding="utf-8")
    q = queue.Queue()
    def reader():
        for line in p.stdout:
            try: q.put(json.loads(line))
            except ValueError: pass
        q.put(None)
    threading.Thread(target=reader, daemon=True).start()
    seq = 0
    def send(msg):
        p.stdin.write(json.dumps(msg) + "\n")
        p.stdin.flush()
    def request(method, params):
        nonlocal seq
        seq += 1
        send(dict(jsonrpc="2.0", id=seq, method=method, params=params))
        deadline = time.monotonic() + 45
        while True:
            item = q.get(timeout=max(0.01, deadline-time.monotonic()))
            if item is None: raise RuntimeError("Bridge closed")
            if item.get("id") == seq:
                if "error" in item: raise RuntimeError(str(item["error"]))
                return item["result"]
    receipt = {"status":"incomplete", "calls":[]}
    try:
        receipt["server"] = request("initialize", {"protocolVersion":"2024-11-05",
            "capabilities":{}, "clientInfo":{"name":"HiveFallRelay","version":"0.1"}})
        send({"jsonrpc":"2.0","method":"notifications/initialized"})
        tools = {t["name"]:t for t in request("tools/list", {})["tools"]}
        def call(name, args):
            if name not in {"unreal_get_level_actors","unreal_capture_viewport"} or name not in tools:
                raise RuntimeError("Tool unavailable or disallowed: "+name)
            start = time.monotonic()
            result = request("tools/call", {"name":name,"arguments":args})
            receipt["calls"].append({"tool":name,"seconds":round(time.monotonic()-start,3),
                                     "isError":result.get("isError",False)})
            if result.get("isError"): raise RuntimeError(str(result)[:500])
            return result
        actors = call("unreal_get_level_actors", {"limit":1000,"brief":False})
        (out/"actors.json").write_text(json.dumps(actors,indent=2),encoding="utf-8")
        view = call("unreal_capture_viewport", {})
        (out/"viewport-response.json").write_text(json.dumps(view),encoding="utf-8")
        for item in view.get("content",[]):
            if item.get("type") == "image" and item.get("mimeType") in {"image/jpeg","image/png"}:
                data = base64.b64decode(item["data"],validate=True)
                ext = ".jpg" if item["mimeType"]=="image/jpeg" else ".png"
                (out/("viewport"+ext)).write_bytes(data)
                receipt["image_bytes"] = len(data)
                break
        receipt["status"] = "captured" if receipt.get("image_bytes") else "viewport_format_unverified"
    finally:
        (out/"receipt.json").write_text(json.dumps(receipt,indent=2),encoding="utf-8")
        p.stdin.close()
        try: p.wait(timeout=5)
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()
    print(json.dumps(receipt,indent=2))
if __name__ == "__main__":
    main()
