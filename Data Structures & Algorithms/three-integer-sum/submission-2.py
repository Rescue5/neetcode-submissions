class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i in range(len(nums)):
            p1 = i+1
            p2 = len(nums) -1

            while p1 < p2:
                if nums[i] + nums[p1] + nums[p2] == 0:
                    if [nums[i], nums[p1], nums[p2]] not in res:
                        res.append([nums[i], nums[p1], nums[p2]])
                    p1+=1
                    p2-=1
                    continue
                elif nums[i] + nums[p1] + nums[p2] < 0:
                    p1+=1
                    continue
                else:
                    p2-=1
                    continue
        return res
                