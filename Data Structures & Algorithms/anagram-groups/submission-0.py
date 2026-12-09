class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        
        for c in strs:
            key = "".join(sorted(c))
            group = groups.get(key, [])
            group.append(c)
            groups[key] = group
        return list(groups.values())

            
