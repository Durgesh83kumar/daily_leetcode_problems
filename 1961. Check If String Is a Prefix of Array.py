class Solution(object):
    def isPrefixString(self, s, words):
        i = 0
        n = len(s)
        for word in words:
            for c in word:
                if i == n or s[i] != c:
                    return False
                i += 1
            if i == n:
                return True
        return False