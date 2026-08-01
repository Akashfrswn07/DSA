class Solution {
public:
    bool isMatch(string s, string p) {
        int n = s.size();
        int m = p.size();

        vector<vector<int>> dp(n + 1, vector<int>(m + 1, -1));

        function<bool(int, int)> solve = [&](int i, int j) -> bool {

            if (j == m)
                return i == n;

            if (dp[i][j] != -1)
                return dp[i][j] == 1;

            bool firstMatch = (i < n && (s[i] == p[j] || p[j] == '.'));

            bool ans;

            if (j + 1 < m && p[j + 1] == '*') {
                ans = solve(i, j + 2);

                if (firstMatch)
                    ans = ans || solve(i + 1, j);
            } else {
                ans = firstMatch && solve(i + 1, j + 1);
            }

            dp[i][j] = ans ? 1 : 0;
            return ans;
        };

        return solve(0, 0);
    }
};