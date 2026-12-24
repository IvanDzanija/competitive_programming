// #pragma GCC target("avx2,bmi,bmi2,fmi,lzcnt,popcnt")
#include <bits/stdc++.h>

#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#include <numeric>
typedef long long ll;
typedef unsigned long long ull;
typedef long double ld;
#define INF (ll)1e9
#define all(x) (x).begin(), (x).end()
#define MOD (ll)(998244353)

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

constexpr ll maxN = 1e6 + 1;
inline ll mul(ll a, ll b) { return (a * b) % MOD; }

// Exponantiation by squaring
inline ll pow(ll a, ll b) {
  if (b == 0) {
    return 1;
  }
  ll res = 1;
  while (b > 0) {
    if (b & 1) {
      res = (res * a) % MOD;
    }
    a = (a * a) % MOD;
    b >>= 1;
  }
  return res;
}

// Modular inverse for prime modulus
inline ll mod_inv(ll num) { return pow(num, MOD - 2); }

// Factorials
ll factorial[maxN];
inline void precalc_factorial(void) {
  factorial[0] = 1;
  for (ll i = 1; i < maxN; i++) {
    factorial[i] = mul(factorial[i - 1], i);
  }
}

inline ll nCr(ll n, ll r) {
  return factorial[n] * mod_inv(factorial[r]) % MOD *
         mod_inv(factorial[n - r]) % MOD;
}

void solve(void) {
  ll n;
  cin >> n;
  string s;
  cin >> s;
  ll zb = 0;
  ll ob = 0;
  ll ones = accumulate(s.begin(), s.end(), 0ll) - n * '0';
  ll zeros = n - ones;
  if (zeros == 0 or ones == 0) {
    cout << 1 << endl;
    return;
  }
  s += (s[n - 1] == '0') ? '1' : '0';
  for (ll i = 1; i <= n; ++i) {
    if (s[i] == s[i - 1]) {
      continue;
    }
    if (s[i] == '0') {
      ++ob;
    } else {
      ++zb;
    }
  }
  cout << nCr(ones - 1, ob - 1) * nCr(zeros - 1, zb - 1) % MOD << endl;

  return;
}

signed main(void) {
  std::ios_base::sync_with_stdio(0), std::cin.tie(0), std::cout.tie(0);
  ll tc = 1;
  cin >> tc;
  precalc_factorial();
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
