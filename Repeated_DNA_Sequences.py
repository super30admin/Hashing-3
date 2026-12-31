# Time Complexity : O(N) since we are only getting 10 substring each time so that is constant
# Space Complexity : O(N)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Your code here along with comments explaining your approach
# Use HashMap to store the count of substring of length 10
# Another approach is to use RollingHash

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        seqdict = {}
        result = []
        hash_val = 0
        mapping = {'A': 1, 'C': 2, 'G': 3, 'T': 4}
        posFac = 4 ** 10
        for i in range(len(s)):
            hash_val = hash_val * 4 + mapping[s[i]]
            if i >= 10:
                hash_val -= posFac * mapping[s[i-10]]
            if i >= 9:
                if hash_val not in seqdict:
                    seqdict[hash_val] = 1
                else:
                    seqdict[hash_val] += 1
                if seqdict[hash_val] == 2:
                    result.append(s[i-9:i+1])
        return result

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        seqdict = {}
        result = []
        for i in range(len(s)):
            seq = s[i:i+10]
            if seq not in seqdict:
                seqdict[seq] = 1
            else:
                seqdict[seq] += 1
            if seqdict[seq] == 2:
                result.append(seq)
        return result

