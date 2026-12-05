class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_set = set(s)
        t_set = set(t)
        if len(s_set) != len(t_set) or s_set != t_set:
            return False

        s_dict = {x: 0 for x in s_set}
        t_dict = {x: 0 for x in t_set}

        for x in s:
            s_dict[x] +=1
        for x in t:
            t_dict[x] +=1 

        print(s_dict, t_dict)
        
        for k, v in s_dict.items():
            if t_dict[k] != v:
                return False
        return True