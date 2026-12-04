// #pragma GCC target("avx2,bmi,bmi2,fmi,lzcnt,popcnt")
#include <algorithm>
#include <bits/stdc++.h>

#include <climits>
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
  ll n;
  cin >> n;
  vector<vector<ll>> vec(n);
  for (ll i = 1; i < n; ++i) {
    ll x;
    cin >> x;
    --x;
    vec[x].push_back(i);
    vec[i].push_back(x);
  }
  ll m;
  cin >> m;
  vector<ll> dms(m);
  for (auto &x : dms) {
    ll y;
    cin >> y;
    x = --y;
  }
  if (m <= 1) {
    cout << 0 << endl;
    return;
  }
  ranges::sort(dms);

  vector<ll> ans;
  cout << m - 1 << ' ';
  if (dms[0] == 0) {
    for (ll i = 1; i < m; ++i) {
      cout << dms[i] + 1 << ' ';
    }
  } else {
    vector<ll> deps(n);
    queue<tuple<ll, ll, ll>> q;
    q.push({0, -1, 0});
    while (!q.empty()) {
      auto [v, p, d] = q.front();
      q.pop();
      deps[v] = d;
      for (auto u : vec[v]) {
        if (u != p) {
          q.push({u, v, d + 1});
        }
      }
    }
    ll mn = LLONG_MAX;
    ll ind = 0;
    for (auto x : dms) {
      if (deps[x] < mn) {
        mn = deps[x];
        ind = x;
      }
    }
    for (ll i = 0; i < m; ++i) {
      if (dms[i] != ind) {
        cout << dms[i] + 1 << ' ';
      }
    }
  }
  cout << endl;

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
