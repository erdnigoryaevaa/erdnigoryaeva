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
Result solve(double a, double b, double c) {
    Result r; vector<double> t;
    if (a == 0) { if (b == 0) { r.all = c == 0; return r; } t.push_back(-c/b); }
    else { double d = b*b-4*a*c; r.d = d;
        if (d >= 0) { t.push_back((-b-sqrt(d))/(2*a)); t.push_back((-b+sqrt(d))/(2*a)); }
    }
    for (double v : t) if (v >= 0) { r.roots.insert(v == 0 ? 0 : -sqrt(v)); r.roots.insert(sqrt(v)); }
    return r;
}
int main(int argc, char** argv) {
    try { double a=read(argc,argv,1,'A'); double b=read(argc,argv,2,'B'); double c=read(argc,argv,3,'C'); show(solve(a,b,c)); }
    catch (const exception& e) { cerr << e.what() << '\n'; return 1; }
}
