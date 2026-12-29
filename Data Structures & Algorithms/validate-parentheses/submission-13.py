class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2: return False
        hash_brac = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }

        open_brac = []
        
        for x in s:
            if x not in hash_brac:
                open_brac.append(x)
            else:
                if not open_brac:
                    return False
                elif hash_brac[x] == open_brac[-1]:
                    open_brac.pop()
                else:
                    return False
        if open_brac: 
            return False
        return True

