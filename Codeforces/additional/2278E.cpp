// #pragma GCC target("avx2,bmi,bmi2,fmi,lzcnt,popcnt")
#include <bits/stdc++.h>

#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#include <functional>
#include <queue>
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
  vector<pair<ll, ll>> even;
  vector<pair<ll, ll>> odd;
  priority_queue<pair<ll, ll>, vector<pair<ll, ll>>, greater<pair<ll, ll>>> epq;
  priority_queue<pair<ll, ll>, vector<pair<ll, ll>>, greater<pair<ll, ll>>> opq;
  priority_queue<tuple<ll, ll, ll>> pq;
  vector<ll> vec(n);

  for (ll i = 0; i < n; ++i) {
    ll x;
    cin >> x;
    vec[i] = x;
    if (n == 1) {
      cout << x << endl;
      return;
    }
    if (i % 2 == 0) {
      even.push_back({abs(x), x});
      epq.push({x, i});
    } else {
      odd.push_back({abs(x), x});
      opq.push({x, i});
    }
    pq.push({abs(x), x, i});
  }
  ll ans = 0;
  vector<bool> taken(n, false);
  while (!pq.empty()) {
    auto [a, val, ind] = pq.top();
    // cout << a << ' ' << val << ' ' << ind << endl;
    pq.pop();
    if (taken[ind]) {
      continue;
    }
    if (val >= 0) {
      ans += val;
      taken[ind] = true;
    } else {
      if (ind % 2 == 0) {
        if (opq.empty()) {
          break;
        }
        auto [vl, i] = opq.top();
        opq.pop();
        bool empt = false;
        while (taken[i]) {
          if (opq.empty()) {
            empt = true;
            break;
          }
          vl = opq.top().first, i = opq.top().second;
          opq.pop();
        }
        if (empt) {
          break;
        }
        taken[i] = true;
        ans -= vl;
      } else {
        if (opq.empty()) {
          break;
        }
        auto [vl, i] = epq.top();
        epq.pop();
        bool empt = false;
        while (taken[i]) {
          if (epq.empty()) {
            empt = true;
            break;
          }
          vl = epq.top().first, i = epq.top().second;
          epq.pop();
        }
        if (empt) {
          break;
        }
        taken[i] = true;
        ans -= vl;
      }
      ans -= val;
      taken[ind] = true;
    }
    // cout << ans << endl;
    // for (auto x : taken) {
    //   cout << x << ' ';
    // }
    // cout << endl;
  }
  for (ll i = 0; i < n; ++i) {
    if (!taken[i]) {
      ans += vec[i];
    }
  }
  cout << ans << endl;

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
