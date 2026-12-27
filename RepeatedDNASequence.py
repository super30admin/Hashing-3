from typing import List

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:

        # Store all previously encountered sequences
        seen = set()

        # Store sequences that occur more than once
        repeated = set()

        # Slide a fixed-size window of length 10
        for i in range(len(s) - 9):

            # Extract the current 10-character sequence
            sequence = s[i:i + 10]

            # If the sequence has already been encountered,
            # it is a repeated DNA sequence
            if sequence in seen:
                repeated.add(sequence)

            # Mark the sequence as seen
            seen.add(sequence)

        # Convert the set into a list
        return list(repeated)


# Time Complexity: O(n)
#
# n is the length of the DNA string.
#
# There are at most n - 9 windows.
# Extracting a substring of length 10 takes O(10).
# Hash set lookup and insertion take O(1) average time
# because the substring length is fixed.
#
# Overall: O(n * 10) = O(n).


# Auxiliary Space Complexity: O(n)
#
# The seen set can store up to n - 9 unique sequences.
# Each sequence contains exactly 10 characters.
# The repeated set can also store O(n) sequences.
#
# Overall: O(n).