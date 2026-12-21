class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for st in strs:
            encoded += str(len(st))+"#"+st
        return encoded

    def decode(self, s: str) -> List[str]:
        i = 0
        lenght = ""
        res = []
        while i < len(s):
            if s[i] != '#':
                lenght += s[i]
                i+=1
            else:
                end_of_part = i+1+int(lenght)
                res.append(s[i+1:end_of_part])
                i = end_of_part
                lenght = ""
        return res

