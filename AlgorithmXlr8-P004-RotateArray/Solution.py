def main():
    n, k = map(int, input().split())
    nums = list(map(int, input().split()))

    # Write your solution here.
    # Print nums after rotating it to the right by k steps, space-separated.

    l = 0
    r = len(nums)-1
    for i in range(k):
        nums.insert(l,nums[r])
        nums.pop()
    print(nums)


if __name__ == "__main__":
    main()
