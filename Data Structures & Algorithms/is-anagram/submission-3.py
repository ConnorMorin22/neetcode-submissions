class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_dict = {}
        t_dict = {}

        for i in s:
            if i not in s_dict:
                s_dict[i] = 0
            s_dict[i] += 1

        for i in t:
            if i not in t_dict:
                t_dict[i] = 0
            t_dict[i] += 1

        if t_dict == s_dict:
            return True

        return False
