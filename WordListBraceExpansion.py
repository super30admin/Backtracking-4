from typing import List

class Solution:
    def expand(self, s: str) -> List[str]:

        groups = []
        i = 0

        # Step 1: Parse the string into groups of choices
        while i < len(s):

            # If we encounter an opening brace
            if s[i] == "{":

                j = i + 1

                # Find the corresponding closing brace
                while s[j] != "}":
                    j += 1

                # Extract and split the available choices
                choices = s[i + 1:j].split(",")

                # Sort choices for lexicographical order
                groups.append(sorted(choices))

                # Move past the closing brace
                i = j + 1

            else:

                # A normal character has only one choice
                groups.append([s[i]])
                i += 1

        result = []

        # Step 2: Generate all possible combinations
        def backtrack(index, path):

            # Base case: one choice from every group
            if index == len(groups):

                result.append("".join(path))
                return

            # Explore every choice in the current group
            for char in groups[index]:

                # Choose
                path.append(char)

                # Explore the next group
                backtrack(index + 1, path)

                # Undo the choice
                path.pop()

        backtrack(0, [])

        return result


# Time Complexity: O(L + K * M)
#
# L is the length of the input string.
# M is the number of groups (length of each output word).
# K is the total number of generated words.
#
# Parsing the input takes O(L).
# Sorting each group takes constant time per group
# because there are at most 26 lowercase letters.
#
# Generating K words of length M takes O(K * M).
#
# Overall: O(L + K * M).
#
# In the worst case, K grows exponentially with
# the number of groups.


# Auxiliary Space Complexity: O(L)
#
# Parsed groups: O(L).
# Backtracking recursion stack: O(M).
# Current path: O(M).
#
# Since M <= L, auxiliary space is O(L).


# Output Space Complexity: O(K * M)
#
# We store K generated words,
# each containing M characters.