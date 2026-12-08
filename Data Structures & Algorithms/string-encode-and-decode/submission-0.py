class Solution:

    def encode(self, strs: List[str]) -> str:
        final = ''
        for s in strs:
            final+=str(len(s))+"#"+s+"#"
        return final

    def decode(self, s: str) -> List[str]:
        final_arr = []
        while s:
            arr = s.split('#', 1)
            curr_len = int(arr[0])
            string = arr[1][:curr_len]
            final_arr.append(string)
            s = s[curr_len+len(str(curr_len))+2:]
        return final_arr
