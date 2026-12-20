// FrameCheck: bounded, streaming input and exact nearest-rank frame percentiles.
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#include <cstdio>
#endif
#include <algorithm>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string_view>
#include <system_error>
#include <vector>

using Time = std::uint32_t;
constexpr Time max_time = 60'000'000;
constexpr std::size_t max_frames = 1'000'000;

bool parse(std::string_view text, Time& out) {
    const auto end = text.data() + text.size();
    const auto r = std::from_chars(text.data(), end, out);
    return r.ec == std::errc{} && r.ptr == end && out > 0 && out <= max_time;
}

int error(const char* what) {
    std::cerr << "framecheck: " << what << '\n';
    return 2;
}

int analyze(std::istream& input, Time budget) {
    std::vector<Time> frames;
    std::uint64_t total = 0;
    std::size_t late = 0;
    char line[32]{};
    while (input.getline(line, sizeof line)) {
        auto size = static_cast<std::size_t>(input.gcount());
        if (!input.eof() && size > 0) --size;
        if (size > 0 && line[size-1] == '\r') --size;
        Time t = 0;
        if (!parse({line, size}, t)) return error("expected one positive integer in microseconds per line");
        if (frames.size() == max_frames) return error("too many frames");
        total += t;
        if (t > budget) ++late;
        frames.push_back(t);
    }
    if (input.bad() || !input.eof()) return error("read error or overlong line");
    if (frames.empty()) return error("empty trace");
    std::sort(frames.begin(), frames.end());
    const auto pct = [&](std::size_t p) { return frames[(p*frames.size()+99)/100-1]; };
    const auto p95 = pct(95);
    std::cout << "{\"frames\":" << frames.size() << ",\"total_us\":" << total
              << ",\"p50_us\":" << pct(50) << ",\"p95_us\":" << p95
              << ",\"p99_us\":" << pct(99) << ",\"max_us\":" << frames.back()
              << ",\"budget_us\":" << budget << ",\"over_budget\":" << late
              << ",\"pass\":" << (p95 <= budget ? "true" : "false") << "}\n";
    return p95 <= budget ? 0 : 1;
}

int main(int argc, char** argv) {
#ifdef _WIN32
    if (_setmode(_fileno(stdin), _O_BINARY) == -1) return error("stdin mode unavailable");
#endif
    Time budget = 16667;
    int pos = 1;
    if (argc > 1 && std::string_view(argv[1]) == "--help") {
        std::cout << "framecheck [--budget-us N] [file|-]\nOne frame duration in integer microseconds per line. "
                     "Default 16667. Exit 0: p95 within budget, 1: over budget, 2: invalid input.\n";
        return 0;
    }
    if (argc > 1 && std::string_view(argv[1]) == "--budget-us") {
        if (argc < 3 || !parse(argv[2], budget)) return error("invalid budget");
        pos = 3;
    }
    if (argc > pos+1) return error("too many arguments");
    if (argc == pos || std::string_view(argv[pos]) == "-") return analyze(std::cin, budget);
    std::ifstream file(argv[pos], std::ios::binary);
    if (!file) return error("cannot open trace");
    return analyze(file, budget);
}
