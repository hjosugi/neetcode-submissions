from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""
        count_t = Counter(t)
        window = {}

        have, need = 0, len(count_t)
        res = [-1, -1]
        res_len = float("inf")
        l = 0

        for r, c in enumerate(s):
            window[c] = window.get(c, 0) + 1

            if c in count_t and window[c] == count_t[c]:
                have += 1

            while have == need:
                if r-l+1 < res_len:
                    res =[l,r]
                    res_len = r-l+1
                left_char = s[l]
                window[left_char] -= 1
                if left_char in count_t and window[left_char] < count_t[left_char]:
                    have -= 1
                l+=1
        l,r = res
        return s[l:r+1] if res_len != float("inf") else ""