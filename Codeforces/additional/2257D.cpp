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
  ll s, q;
  cin >> s >> q;

  vector<pair<ll, ll>> facts;
  for (ll i = 1; i * i <= s; ++i) {
    if (s % i == 0) {
      facts.push_back({i, s / i});
    }
  }
  auto revd =
      facts | std::views::reverse | std::views::transform([](const auto &p) {
        return std::pair{p.second, p.first};
      });

  facts.reserve(2 * facts.size());

  std::ranges::copy(revd, std::back_inserter(facts));
  // for (auto x : facts) {
  //   cout << x.first << ' ' << x.second << endl;
  // }
  vector<ll> prefix;
  ll tot = 0;
  ll prev = 0;
  for (auto [x, y] : facts) {
    ll dx = x - prev;
    tot += dx * y;
    prev = x;
    prefix.push_back(tot);
  }
  // for (auto x : prefix) {
  //   cout << x << ' ';
  // }
  // cout << endl;

  vector<pair<ll, ll>> frev;
  for (auto it = facts.rbegin(); it != facts.rend(); ++it) {
    frev.push_back(*it);
  }

  while (q--) {
    ll x, y;
    cin >> x >> y;
    if (x == 1) {
      cout << min(y, s) << endl;
      continue;
    }
    if (y == 1) {
      cout << min(x, s) << endl;
      continue;
    }
    ll res = 0;
    auto it =
        ranges::upper_bound(frev, make_pair(y, -1), greater<pair<ll, ll>>());
    if (it != frev.begin()) {
      it = std::prev(it);

      ll cx = it->second;
      if (x < cx) {
        // cout << "tu" << endl;
        cout << x * y << endl;
        continue;
      }
      res = cx * y;
      // cout << it->first << ' ' << it->second << endl;
      // cout << res << endl;

      it = ranges::lower_bound(facts, make_pair(cx, -1));
      ll ind = distance(facts.begin(), it);
      // cout << ind << endl;
      res -= prefix[ind];
      // cout << res << endl;
    }
    it = ranges::upper_bound(facts, make_pair(x, -1));
    it = std::prev(it);
    ll cx = it->first;
    ll ind = distance(facts.begin(), it);
    res += prefix[ind];
    // cout << ind << endl;
    // cout << res << endl;

    it = next(it);
    if (it != facts.end()) {
      res += (x - cx) * it->second;
    }
    // cout << it->first << ' ' << it->second << endl;
    cout << res << endl;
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
