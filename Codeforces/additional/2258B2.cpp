// #pragma GCC target("avx2,bmi,bmi2,fmi,lzcnt,popcnt")
#include <bit>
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

ll calc_max(ll step, ll m, vector<pair<ll, ll>> &mp, vector<ll> &prefix,
            vector<ll> &sum) {
  // cout << "Step: " << step << endl;
  ll ans = 0;
  ll curr = 1 << step;
  for (ll i = 1; i <= m >> step; ++i) {
    // cout << i << ": " << endl;

    auto lk = make_pair(i * curr, -1);
    auto it = ranges::lower_bound(mp, lk);
    ll lkind = distance(mp.begin(), it);
    // cout << "Lind " << lkind << endl;

    ll cnt = 0;
    ll prev = sum[i - 1];
    for (ll j = 2 * i - 1, k = 1; j < i * curr; j += i, ++k) {
      // cout << j << ' ' << sum[j] << endl;
      ll curr = sum[j] - prev;
      cnt += curr * k;
      prev = sum[j];
    }
    // ll cnt = sum[lkind] - sum[bind];
    // cout << cnt << endl;
    if (it != mp.end()) {
      if (it->first == i * curr) {
        cnt += it->second * curr;
        ++lkind;
      }
      // cout << cnt << endl;
      cnt += (prefix[prefix.size() - 1] - prefix[lkind]) * (curr - 1);
    }
    // cout << cnt << endl;
    ans = max(ans, cnt);
  }
  return ans;
}

void solve(void) {
  ll n, m;
  cin >> n >> m;
  map<ll, ll> mp;
  ll tot = 0;
  ll mx = 0;
  for (ll i = 0; i < n; ++i) {
    ll x;
    cin >> x;
    tot += x;
    ++mp[x];
    mx = max(mx, 64LL - __builtin_clzll(x - 1));
  }
  vector<pair<ll, ll>> vec;
  vector<ll> prefix(1, 0);
  vector<ll> sum(m + 1);
  ll cnt = 0;
  for (auto [x, y] : mp) {
    cnt += y;
    vec.push_back({x, y});
    // cout << x << ' ' << y << endl;
    prefix.push_back(cnt);
  }
  ll c = 0;
  for (ll i = 0; i <= m; ++i) {
    if (mp.contains(i)) {
      c += mp[i];
    }
    sum[i] = c;
  }

  for (ll i = 1; i <= m; ++i) {
    if (i < mx) {
      cout << calc_max(i, m, vec, prefix, sum) << ' ';
    } else {
      cout << tot << ' ';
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
