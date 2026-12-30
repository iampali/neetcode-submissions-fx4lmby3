class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        output = []
        if len(s) > 12:
            return output

        def helper(index, dots, currIP):
            if dots == 4 and index == len(s):
                output.append(currIP[:-1])
                return
            
            if dots > 4:
                return
            
            for j in range(index, min(index + 3, len(s))):
                if index != j and s[index] == "0":
                    continue
                if int(s[index:j+1]) < 256:
                    helper(j+1, dots + 1, currIP + s[index:j+1] + ".")

        helper(0, 0, "")
        return output
