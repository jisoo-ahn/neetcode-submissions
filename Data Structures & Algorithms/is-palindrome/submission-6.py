class Solution:
    def isPalindrome(self, s: str) -> bool:
        import string
        table = s.maketrans("", "", string.punctuation)
        s = s.translate(table).replace(" ","").lower()
        for i in range(len(s)):
            if s[i] != s[len(s)-i-1]:
                print(s[i],'&',s[len(s)-i-1])
                return False
        return True
        