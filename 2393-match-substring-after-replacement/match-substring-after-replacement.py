class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        can_replace = [[False] * 128 for _ in range(128)]
        
        # Every character can match itself without replacement
        for i in range(128):
            can_replace[i][i] = True
            
        # Populate the allowed single-step mappings
        for old_char, new_char in mappings:
            can_replace[ord(old_char)][ord(new_char)] = True
            
        n, m = len(s), len(sub)
        
        # Check every possible starting position in s
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if not can_replace[ord(sub[j])][ord(s[i + j])]:
                    match = False
                    break
            if match:
                return True
                
        return False