class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            sort_string = ''.join(sorted(s))
            
            if sort_string in groups.keys():
                groups[sort_string].append(s)
            else:
                groups[sort_string] = [s]

                

        return list(groups.values())



        