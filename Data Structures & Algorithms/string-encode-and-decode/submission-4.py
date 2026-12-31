class Solution:

    def encode(self, strs: List[str]) -> str:

        res = ""
        for s in strs:
            res += str(len(s))
            res += "#"
            res += s
        return res

    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        res = []
        i = 0
        while i < len(s):
            read_amount = ""
            while s[i] != "#":
                read_amount += s[i]
                i += 1
            if s[i] == "#":
                read_amount = int(read_amount)
                res.append(s[i + 1: i + 1 + read_amount])
                i += 1 + read_amount
        return res