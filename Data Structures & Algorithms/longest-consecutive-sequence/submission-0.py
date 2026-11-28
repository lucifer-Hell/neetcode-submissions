class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        con_set=set(nums)
        largest_len=1
        for ele in con_set:
            # if there is no predecssoor start at this poit 
            if ele-1 not in con_set: 
                curr_len=1
                curr_ele=ele
                while curr_ele+1 in con_set:
                    curr_len+=1
                    curr_ele=curr_ele+1
                largest_len=max(largest_len,curr_len)
        return largest_len

        

        