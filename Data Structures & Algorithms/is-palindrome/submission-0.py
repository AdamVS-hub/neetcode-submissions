class Solution:
    def isPalindrome(self, s: str) -> bool:
        is_pal = True
        # strls = s.lower().split()
        strls = []
        for i in s:
            if i.isalnum():
                strls.append(i.lower())

        for i in range(0, int(len(strls)/2)):
            if strls[i] != strls[len(strls)-i-1]:
                is_pal = False
                break
        if is_pal:
            return True
        return False
        