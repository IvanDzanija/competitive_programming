// #pragma GCC target("avx2,bmi,bmi2,fmi,lzcnt,popcnt")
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
vector<vector<ll>> createSparseTable(const vector<ll> &arr) {
  int N = arr.size();
  int K = __lg(N);

  vector<vector<ll>> sparseTable(N, vector<ll>(K + 1));

  for (int i = 0; i < N; i++) {
    sparseTable[i][0] = arr[i];
  }

  for (int j = 1; j <= K; ++j) {
    int len = 1 << j;
    for (int i = 0; i + len - 1 < N; ++i) {
      sparseTable[i][j] =
          max(sparseTable[i][j - 1], sparseTable[i + len / 2][j - 1]);
    }
  }

  return sparseTable;
}

ll query(const vector<vector<ll>> &st, int l, int r) {
  if (l > r)
    return 0;
  int k = __lg(r - l + 1);
  return max(st[l][k], st[r - (1 << k) + 1][k]);
}
ll tc = 0;
void solve(void) {
  ll n;
  cin >> n;
  ++tc;
  vector<ll> vec(n);
  ll mdiff = 0;
  vector<ll> inds;
  vector<ll> diffs;
  for (ll i = 0; i < n; ++i) {
    cin >> vec[i];
    if (i > 0) {
      ll d = abs(vec[i] - vec[i - 1]);
      diffs.push_back(d);
      if (d > mdiff) {
        mdiff = d;
        inds.clear();
        inds.push_back(i - 1);
      } else if (d == mdiff) {
        inds.push_back(i - 1);
      }
    }
  }
  if (tc == 74) {
    for (auto x : vec) {
      // cout << x << ",";
    }
    cout << endl;
  }
  if (inds.size() >= 3) {
    cout << mdiff << endl;
  } else if (inds.size() == 2) {
    ll l = inds[0] + 1;
    ll r = inds[1];
    while (l < r) {
      swap(vec[l], vec[r]);
      vec[l++] *= 2;
      vec[r--] *= 2;
    }
    if (l == r) {
      vec[l] *= 2;
    }
    ll ans = 0;
    for (ll i = 1; i < n; ++i) {
      ll diff = abs(vec[i] - vec[i - 1]);
      ans = max(ans, diff);
    }
    cout << min(ans, mdiff) << endl;
  } else {
    auto st = createSparseTable(diffs);
    ll ind = inds[0];
    ll ans = mdiff;
    for (ll i = 0; i <= ind; ++i) {
      // cout << i << '-' << ind << endl;
      ll p1 = query(st, ind + 1, diffs.size() - 1);
      ll p2 = query(st, 0, i - 2);
      ll p3 = query(st, i, ind - 1) * 2;
      ll curr = 0;
      curr = max(curr, p1);
      curr = max(curr, p2);
      curr = max(curr, p3);
      // cout << p1 << ' ' << p2 << ' ' << p3 << endl;
      ll p4 = 0;
      if (i > 0) {
        ll c1 = vec[i - 1]; // left
        ll c2 = vec[ind];   // right
                            //  cout << c1 << ' ' << c2 << endl;
        p4 = abs(c1 - 2 * c2);
        //  cout << p4 << endl;
        curr = max(curr, p4);
      }
      ll c1 = vec[i];
      ll c2 = vec[ind + 1];
      ll p5 = abs(2 * c1 - c2);
      // cout << c1 << ' ' << c2 << endl;
      // cout << p5 << endl;
      curr = max(curr, p5);
      ans = min(ans, curr);
    }
    // cout << ans << endl;
    //  cout << "tu" << endl;
    for (ll i = ind + 1; i < n; ++i) {
      // cout << ind << '-' << i << endl;
      ll p1 = query(st, 0, ind - 1);
      ll p2 = query(st, i + 1, diffs.size() - 1);
      ll p3 = query(st, ind + 1, i - 1) * 2;
      // cout << p1 << ' ' << p2 << ' ' << p3 << endl;
      ll curr = 0;
      curr = max(curr, p1);
      curr = max(curr, p2);
      curr = max(curr, p3);
      ll c1 = vec[i];
      ll c2 = vec[ind];
      ll p4 = abs(c2 - 2 * c1);
      // cout << c1 << ' ' << c2 << endl;
      // cout << p4 << endl;
      curr = max(curr, p4);
      if (i + 1 < n) {
        ll c1 = vec[i + 1];
        ll c2 = vec[ind + 1];
        ll p5 = abs(c1 - 2 * c2);
        //  cout << c1 << ' ' << c2 << endl;
        //  cout << p5 << endl;
        curr = max(curr, p5);
      }
      ans = min(ans, curr);
    }

    cout << ans << endl;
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
