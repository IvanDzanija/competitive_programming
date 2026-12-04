// #pragma GCC target("avx2,bmi,bmi2,fmi,lzcnt,popcnt")
#include <bits/stdc++.h>

#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
typedef long long ll;
typedef unsigned long long ull;
typedef long double ld;
#define INF (ll)1e9
#define all(x) (x).begin(), (x).end()
#define MOD (ll)(1e9 + 7)

using namespace __gnu_pbds;
using namespace std;
mt19937 rnd(chrono::steady_clock::now().time_since_epoch().count());
template <typename T>
using indexed_set = tree<T, null_type, std::less<T>, rb_tree_tag,
                         tree_order_statistics_node_update>;
struct custom_hash {
  static ull splitmix64(ull x) {
    // http://xorshift.di.unimi.it/splitmix64.c
    x += 0x9e3779b97f4a7c15;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9;
    x = (x ^ (x >> 27)) * 0x94d049bb133111eb;
    return x ^ (x >> 31);
  }
  size_t operator()(ull x) const {
    static const ull FIXED_RANDOM =
        chrono::steady_clock::now().time_since_epoch().count();
    return splitmix64(x + FIXED_RANDOM);
  }
};
void solve(void) {
  ll n, q;
  cin >> n >> q;
  vector<ll> a, b;
  string s;
  cin >> s;
  for (auto x : s) {
    a.push_back(x - '0');
  }
  cin >> s;
  for (auto x : s) {
    b.push_back(x - '0');
  }
  vector<tuple<ll, ll, ll>> p(n + 1, {0, 0, 0});
  for (ll i = 1; i <= n; ++i) {
    p[i] = p[i - 1];
    auto &[c1, c2, c3] = p[i];
    if (a[i - 1] == b[i - 1]) {
      ++c1;
    } else if (a[i - 1] == 0) {
      ++c2;
    } else {
      ++c3;
    }
  }
  while (q--) {
    ll x, y;
    cin >> x >> y;
    // cout << x << ' ' << y << endl;
    auto [c1, c2, c3] = p[y];
    auto [d1, d2, d3] = p[x - 1];
    c1 -= d1, c2 -= d2, c3 -= d3;
    // cout << c1 << ' ' << c2 << ' ' << c3 << endl;
    ll k = max(c2, c3) - min(c2, c3);
    if (k <= c1) {
      cout << "YES" << endl;
    } else {
      cout << "NO" << endl;
    }
  }

  return;
}

signed main(void) {
  std::ios_base::sync_with_stdio(0), std::cin.tie(0), std::cout.tie(0);
  ll tc = 1;
  cin >> tc;
  while (tc--) {
    solve();
#ifdef LOCAL
    cout << "--------------------------------------------" << endl;
#endif
  }

#ifdef LOCAL
  cerr << "Finished in " << clock() * 1.0 / CLOCKS_PER_SEC << " sec" << endl;
#endif
  return 0;
}
