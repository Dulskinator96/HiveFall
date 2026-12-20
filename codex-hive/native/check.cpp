// Independent geometry oracle for the Research Annex reference route (metres).
#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Pose { double t, x, z, yaw, pitch; };
struct Box { double x, z, halfX, halfZ; };

bool hits(const Pose& a, const Pose& b, const Box& box) {
    // Clip the whole segment against the expanded rack, including tangency.
    double enter = 0.0, leave = 1.0;
    auto clip = [&](double origin, double delta, double half) {
        half += 0.26;
        if (std::abs(delta) < 1e-12) return std::abs(origin) <= half;
        double low = (-half-origin)/delta, high = (half-origin)/delta;
        if (low > high) std::swap(low,high);
        enter = std::max(enter,low);
        leave = std::min(leave,high);
        return enter <= leave;
    };
    return clip(a.x-box.x,b.x-a.x,box.halfX) &&
           clip(a.z-box.z,b.z-a.z,box.halfZ);
}

int fail(const char* why, std::size_t row) {
    std::cerr << why << " at sample " << row << '\n';
    return 1;
}

int main() {
    std::vector<Box> boxes;
    for (double side : {-1.0,1.0}) {
        for (double x : {1.15,2.43,3.71}) boxes.push_back({side*x,-0.24*x,0.595,0.52});
        for (int i=0;i<14;++i) boxes.push_back({side*2.22,3.0+i*1.35,0.625,0.635});
    }
    Pose last{};
    double peak=0.0, turn=0.0, reach=-8.0, length=0.0;
    std::size_t n=0;
    std::string line;
    while (std::getline(std::cin,line)) {
        std::istringstream in(line);
        Pose p{};
        std::string extra;
        if (!(in >> p.t >> p.x >> p.z >> p.yaw >> p.pitch) || (in >> extra))
            return fail("format",n);
        for (double v : std::array<double,5>{p.t,p.x,p.z,p.yaw,p.pitch})
            if (!std::isfinite(v)) return fail("nonfinite",n);
        if (n>=2201 || std::abs(p.t-static_cast<double>(n)/100.0)>1e-7)
            return fail("clock",n);
        if (std::abs(p.x)>=5.7 || p.z<=-7.58 || p.z>=22.58 || std::abs(p.pitch)>.38)
            return fail("bounds",n);
        if ((n==0 || n==2200) && (std::hypot(p.x,p.z+6.1)>1e-6 || std::abs(p.yaw)+std::abs(p.pitch)>1e-6))
            return fail("home",n);
        if (n>0) {
            for (const auto& box : boxes) if (hits(last,p,box)) return fail("collision",n);
            const double ds=std::hypot(p.x-last.x,p.z-last.z);
            peak=std::max(peak,ds*100.0);
            turn=std::max(turn,std::abs(p.yaw-last.yaw)*100.0);
            if (peak>4.4 || turn>1.65) return fail("motion",n);
            length+=ds;
        }
        reach=std::max(reach,p.z);
        last=p;
        ++n;
    }
    if (n!=2201 || reach<5.69) return fail("coverage",n);
    std::cout << "PASS samples=" << n << " sweeps=" << (n-1)*boxes.size()
              << " distance_m=" << length << " peak_mps=" << peak << " peak_radps=" << turn << '\n';
}
