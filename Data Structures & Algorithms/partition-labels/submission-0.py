class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        i = 0

        while i<len(s):
            start = i
            end = s.rfind(s[i])
            j = i + 1
            while j<end:
                end = max(end, s.rfind(s[j]))
                j+=1
            
            res.append(end - start + 1)
            i = end + 1
        return res