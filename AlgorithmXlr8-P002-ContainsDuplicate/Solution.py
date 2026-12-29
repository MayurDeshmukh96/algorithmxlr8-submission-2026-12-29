def main():
    n = int(input())
    nums = list(map(int, input().split()))

    # Write your solution here.
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i] == nums[j]:
                print("true")
                return
    print("false")

    # Print "true" if any value appears at least twice, otherwise "false".


if __name__ == "__main__":
    main()
