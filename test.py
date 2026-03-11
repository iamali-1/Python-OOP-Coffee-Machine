def singleNumber(nums):
    single = 0
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] != nums[j]:
                single = nums[i]
    return single

print(singleNumber([4,1,2,1,2]))