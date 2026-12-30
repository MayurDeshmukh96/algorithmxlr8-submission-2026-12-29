def main():
    n = int(input())
    nums = list(map(int, input().split()))
    l = 0
    r = 0
    
    while r<len(nums):
    # [0,0,1,3,12]
        if nums[r] != 0:
            temp = nums[l]
            nums[l] = nums[r]
            nums[r] = temp
            l+=1
            r+=1 
        else:
            r+=1
    print(nums)

if __name__ == "__main__":
    main()
