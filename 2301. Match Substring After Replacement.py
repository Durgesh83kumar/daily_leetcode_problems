from collections import defaultdict

class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        allowed = defaultdict(set)
        for old_char, new_char in mappings:
            allowed[old_char].add(new_char)
            
        n, m = len(s), len(sub)
        
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in allowed[sub[j]]:
                    match = False
                    break
            if match:
                return True
                
        return False