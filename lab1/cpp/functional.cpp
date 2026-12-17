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
vector<double> expand(double t) {
    if (t < 0) return {}; if (t == 0) return {0}; return {-sqrt(t),sqrt(t)};
}
Result solve(double a, double b, double c) {
    if (a == 0 && b == 0) return {nullopt, {}, c == 0};
    const optional<double> d = a == 0 ? nullopt : optional<double>(b*b-4*a*c);
    const vector<double> t = !d ? vector<double>{-c/b} : *d < 0 ? vector<double>{} : vector<double>{(-b-sqrt(*d))/(2*a),(-b+sqrt(*d))/(2*a)};
    vector<vector<double>> groups;
    transform(t.begin(), t.end(), back_inserter(groups), expand);
    set<double> roots;
    for_each(groups.begin(), groups.end(), [&roots](const auto& g){ roots.insert(g.begin(),g.end()); });
    return {d, roots, false};
}
int main(int argc, char** argv) {
    try { double a=read(argc,argv,1,'A'); double b=read(argc,argv,2,'B'); double c=read(argc,argv,3,'C'); show(solve(a,b,c)); }
    catch (const exception& e) { cerr << e.what() << '\n'; return 1; }
}
