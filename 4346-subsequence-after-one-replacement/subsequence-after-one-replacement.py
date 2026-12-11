class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
        if n == 0:
            return True
        if n > m:
            return False

        # pref[i] = earliest index in t where s[0..i] finishes matching
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break

        # suff[i] = latest index in t where s[i..n-1] starts matching
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        # Try replacing s[k] for each index k
        for k in range(n):
            left_end = pref[k - 1] if k > 0 else -1
            right_start = suff[k + 1] if k + 1 < n else m

            # Check if there is at least 1 character in t between left_end and right_start
            if left_end + 1 < right_start:
                return True

        return False


        