# Native production · FrameCheck

Offline C++20 frame-time analyzer for Windows and Linux x64. Supply one positive integer in microseconds per line via file or stdin. Limits are one million samples and 60 million microseconds per sample. Input lines must fit a 32-byte buffer. No network or external package is required.

Extract the artifact for your OS. Compare the executable SHA-256 to the matching build log. Checksums are not publisher signatures.

Windows PowerShell

    Get-FileHash .\framecheck.exe -Algorithm SHA256
    12400,15500,18100 | .\framecheck.exe --budget-us 16667
    $LASTEXITCODE

Linux

    sha256sum -c SHA256SUMS
    chmod +x framecheck
    printf '12400\n15500\n18100\n' | ./framecheck --budget-us 16667
    echo $?

For a file, use framecheck --budget-us 16667 frames.txt. Percentiles use nearest rank. Exit 0 means p95 meets the budget. Exit 1 means a valid trace exceeded it (expected for the example). Exit 2 means invalid arguments or input. over_budget counts all late frames even when p95 passes. This program analyzes supplied timings. It does not capture GPU clocks.

## Reuse

Run python -I build.py framecheck fresh-output in this directory with Python 3.10+ and Linux GCC with static C++ libraries or an x64 MSVC developer shell. Use a new output directory. Only run reviewed commits.

To add another standalone C++20 CLI, create a sibling folder with the manifest, C++ sources and a Python verifier. The verifier receives the absolute executable path, exits nonzero on failure and prints deterministic JSON with a positive checks count on success. With additional arguments --profile-data N it must instead emit a deterministic input workload. The application must produce deterministic nonempty stdout and exit 0 on that workload. Update workflow app and sanitizer targets. This driver stages locked source files only.

Regenerate SHA256SUMS after reviewing changes. Hash manifest.json, verifier and all sources with LF line endings and two spaces before each filename. Actions use full commit IDs. Trust still depends on the reviewed commit, Python, OS, SDK and installed toolchain. The lock cannot defend against replacement of both source and lock. Receipts identify compiler and inputs. Byte equality is tested within a runner, across separate directories and start times. Future image updates can change output.

## Acceptance

Linux Clang checks memory errors, leaks and undefined behavior before optimized builds. GCC and MSVC build twice. Each binary faces an independent Python oracle, malformed input tests and budget boundary cases. The driver also rejects an altered source, truncated byte sequence and injected slow median. A profile includes process launch, input, sorting and output. Two warmups precede nine measurements. The 1000 ms median limit for 100,000 samples is a coarse stall guard. Compare receipts on equivalent hardware for smaller regressions. Per-platform artifacts expire after 14 days. No automatic release.
