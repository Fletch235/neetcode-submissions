class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        visited = defaultdict(list) #key on the frequency of letters
        for s in strs:
            s = list(s)
            letters = [0] * 26
            for c in s:
                letters[ord(c) - ord("a")] += 1
            visited["".join(str(letters))].append("".join(s))

        return list(visited.values())
