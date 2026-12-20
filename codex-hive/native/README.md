# Annex route check

This C++20 tool reads a sampled camera path in metres and radians from standard input. It checks the JavaScript exporter against a separate set of room bounds. Each line contains seconds, X, Z, yaw and vertical screen offset. The route lasts 22 seconds with 100 samples per second. Every adjacent pair is swept as a straight segment against 34 expanded footprint rectangles. Curvature between samples and native Unreal collision remain unverified.

From the repository root with CMake 3.20+, Python 3, Node and a C++20 compiler:

    cmake -S codex-hive/native -B build
    cmake --build build --config Release --parallel 2
    ctest --test-dir build -C Release --no-tests=error --verbose

The workflow treats warnings as errors, includes ASan and UBSan on Linux, and requires clean runs before and after eight deliberate failures. Review compiler logs and exact revision for each job. A skipped job is not acceptance. The offline viewer embeds the same pose function. Recheck parity on repackaging. Changes to the layout require review of both geometry sources.
