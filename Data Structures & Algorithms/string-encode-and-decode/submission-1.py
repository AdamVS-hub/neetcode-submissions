class Solution:

    def encode(self, strs: List[str]) -> str:
        ls = []
        for i in strs:
            for j in i:
                ls.append(str((ord(j)))+',')
            ls.append('|')
        encoded_string = "".join(ls)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        i = 0
        decoded_strs = []
        while i < len(s):
            word = []
            while s[i] != '|':
                ch = []
                while s[i] != ',':
                    ch.append(s[i])
                    i +=1
                word.append(chr(int("".join(ch))))
                i += 1
            decoded_strs.append("".join(word))
            i += 1
        return decoded_strs
            



