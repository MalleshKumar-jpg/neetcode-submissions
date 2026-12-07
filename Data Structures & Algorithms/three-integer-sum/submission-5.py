class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        pairs = []
        nums.sort()

        for k,a in enumerate(nums):
            if k>0 and a==nums[k-1]:
                continue
            i=k+1
            j=len(nums)-1

            while(i<j):
                sum = nums[i] + nums[j] + nums[k]

                if sum==0:
                    pairs.append([nums[k],nums[i],nums[j]])

                    i+=1
                    while(i<j and nums[i]==nums[i-1]):
                        i+=1
                elif sum<0:
                    i+=1

                elif sum>0:
                    j-=1
        
        return pairs