class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs:
            parts.append(f"{len(s)}#{s}")
        
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        i = 0
        words = []

        while i < len(s):
            separator = s.index("#", i)
            length = int(s[i:separator])

            start = separator + 1
            end = start + length
            words.append(s[start:end])

            i = end

        return words