#include <iostream>
#include <cmath>
#include <set>
#include <vector>
#include <string>
#include <optional>
#include <algorithm>
#include <iterator>
#include <stdexcept>
using namespace std;
struct Result { optional<double> d; set<double> roots; bool all = false; };
double read(int argc, char** argv, int i, char name) {
    string s; bool fromArg = i < argc;
    while (true) {
        if (fromArg) { s = argv[i]; fromArg = false; }
        else { cout << name << " = "; if (!getline(cin, s)) throw runtime_error("Input ended"); }
        try { size_t n; double v = stod(s, &n); if (s.find_first_not_of(" \t\r", n) == string::npos && isfinite(v)) return v; } catch (const exception&) {}
        cout << "Invalid number. Try again.\n";
    }
}
void show(const Result& r) {
    cout << "Discriminant: "; if (r.d) cout << *r.d; else cout << "N/A"; cout << '\n';
    if (r.all) cout << "All real numbers\n";
    else if (r.roots.empty()) cout << "No real roots\n";
    else { cout << "Roots:"; for (double x : r.roots) cout << ' ' << x; cout << '\n'; }
}
class Equation {
    double a,b,c;
public:
    Equation(double a, double b, double c): a(a),b(b),c(c) {}
    Result solve() const {
        Result r;
        auto add = [&r](double t) { if (t >= 0) { r.roots.insert(t == 0 ? 0 : -sqrt(t)); r.roots.insert(sqrt(t)); } };
        if (a == 0) { if (b == 0) r.all = c == 0; else add(-c/b); }
        else { double d = b*b-4*a*c; r.d = d; if (d >= 0) { add((-b-sqrt(d))/(2*a)); add((-b+sqrt(d))/(2*a)); } }
        return r;
    }
};
int main(int argc, char** argv) {
    try { double a=read(argc,argv,1,'A'); double b=read(argc,argv,2,'B'); double c=read(argc,argv,3,'C'); show(Equation(a,b,c).solve()); }
    catch (const exception& e) { cerr << e.what() << '\n'; return 1; }
}
