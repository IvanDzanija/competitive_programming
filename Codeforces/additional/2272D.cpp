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

void dfs(ll v, ll p, const vector<vector<ll>> &g, vector<ll> &inc,
         vector<ll> &exc) {
  inc[v] = 1;
  exc[v] = 0;
  for (auto c : g[v]) {
    if (c == p) {
      continue;
    }
    dfs(c, v, g, inc, exc);
    inc[v] += exc[c];
    exc[v] += max(inc[c], exc[c]);
  }
}

void reconst(ll v, ll p, bool take, vector<ll> &chosen,
             const vector<vector<ll>> &g, const vector<ll> &inc,
             const vector<ll> &exc) {
  if (take) {
    chosen.push_back(v);
    for (auto c : g[v]) {
      if (c == p) {
        continue;
      }
      reconst(c, v, false, chosen, g, inc, exc);
    }
  } else {
    for (auto c : g[v]) {
      if (c == p) {
        continue;
      }
      reconst(c, v, inc[c] >= exc[c], chosen, g, inc, exc);
    }
  }
}

void solve(void) {
  ll k;
  cin >> k;
  vector<pair<ll, ll>> ans;
  vector<vector<vector<ll>>> gs(k);
  bool first = true;
  ll node = -1;
  ll tree = -1;
  for (ll i = 0; i < k; ++i) {
    ll n;
    cin >> n;
    gs[i].resize(n);
    for (ll j = 0; j < n - 1; ++j) {
      ll u, v;
      cin >> u >> v;
      --u, --v;
      gs[i][u].push_back(v);
      gs[i][v].push_back(u);
    }
    vector<ll> inc(n);
    vector<ll> exc(n);
    dfs(0, -1, gs[i], inc, exc);
    vector<ll> chosen;
    reconst(0, -1, inc[0] >= exc[0], chosen, gs[i], inc, exc);
    ranges::sort(chosen);
    ll current = 0;
    for (ll j = 0; j < n; ++j) {
      if (chosen.size() == j) {
        current = j + 1;
        break;
      }
      if (chosen[j] != j) {
        current = j + 1;
        break;
      }
    }
    if (current != 0 && first) {
      first = false;
      node = current;
      tree = i + 1;
    } else {
      if (current == 0) {
        current = 1;
      }
      ans.push_back({current, i + 1});
    }
  }
  if (node == -1) {
    node = 1;
    tree = 1;
  }
  for (auto [nd, tr] : ans) {
    if (first) {
      first = false;
      continue;
    }
    println("{} {} {} {}", tree, node, tr, nd);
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
