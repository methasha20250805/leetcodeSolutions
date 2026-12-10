class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        close_to_open = {")": "(", "}": "{", "]": "["}
        
        for char in s:
            # If it's a closing bracket
            if char in close_to_open:
                # Check if stack is non-empty and top matches the corresponding open bracket
                if stack and stack[-1] == close_to_open[char]:
                    stack.pop()
                else:
                    return False
            # If it's an opening bracket, push onto the stack
            else:
                stack.append(char)
                
        # Valid only if no unmatched opening brackets remain
        return len(stack) == 0
