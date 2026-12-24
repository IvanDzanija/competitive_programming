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
  ll n;
  cin >> n;
  string s1, s2;
  cin >> s1 >> s2;
  deque<ll> v1, v2, v3, v4;
  for (ll i = 0; i < n; ++i) {
    ll c1 = s1[i] - '0';
    if (i % 2 == 0) {
      if (c1 == 0) {
        v1.push_back(i);
      } else {
        v2.push_back(i);
      }
    } else {
      if (c1 == 0) {
        v3.push_back(i);
      } else {
        v4.push_back(i);
      }
    }
  }
  ll ans = 0;
  for (ll i = 0; i < n; ++i) {
    ll curr = s2[i] - '0';
    if (i % 2 == 0) {
      if (curr == 0) {
        if (v1.empty()) {
          cout << -1 << endl;
          return;
        }
        ans += abs(v1.front() - i) / 2;
        v1.pop_front();
      } else {
        if (v2.empty()) {
          cout << -1 << endl;
          return;
        }
        ans += abs(v2.front() - i) / 2;
        v2.pop_front();
      }
    } else {
      if (curr == 0) {
        if (v3.empty()) {
          cout << -1 << endl;
          return;
        }
        ans += abs(v3.front() - i) / 2;
        v3.pop_front();
      } else {
        if (v4.empty()) {
          cout << -1 << endl;
          return;
        }
        ans += abs(v4.front() - i) / 2;
        v4.pop_front();
      }
    }
  }
  cout << ans / 2 << endl;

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
