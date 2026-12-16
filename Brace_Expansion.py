# Time Complexity : O(L*K^L)
# Space Complexity : O(N + n² + n × kⁿ)
# K = Maximum number of choices in any group
# L = Number of groups
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Your code here along with comments explaining your approach
# Parse the input string into individual groups by collecting characters inside braces and ignoring commas. 
# Characters outside braces are treated as individual groups. Sort each group during parsing to ensure that the generated strings are in lexicographical order. 
# Use DFS to explore all possible combinations by selecting one character from each group. Once all groups are processed, append the generated string to the result. 
# Explicit backtracking is not required because strings are immutable in Python and each recursive call creates a new string. 
# Return the result directly without additional sorting.


class Solution:
    def expand(self, s:str) -> list[str]:
        groups = []
        i = 0
        self.result = []
        while i < len(s):
            if s[i] == "{":
                strgroup = ""
                i += 1
                while s[i] != "}":
                    if s[i] != ",":
                        strgroup += s[i]
                    i += 1
                groups.append(sorted(strgroup))
            else:
                groups.append(s[i])
            i += 1
        self.dfs(groups, 0, "")
        return self.result

    def dfs(self, groups, i, newstr):
        if len(groups) == i:
            self.result.append(newstr)
            return
        # Choose and explore
        for ch in groups[i]:
            self.dfs(groups, i+1, newstr+ch)   
        #backtrack
