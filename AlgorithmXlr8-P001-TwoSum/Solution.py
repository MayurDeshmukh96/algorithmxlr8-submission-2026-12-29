def main():
    n, target = map(int, input().split())
    nums = list(map(int, input().split()))
    arr = [(nums[i],i) for i in range(n)]
    arr.sort()

    l = 0
    r = n-1
    obt = []
    while l<r:
        result = arr[l][0] + arr[r][0]
        if result == target:
            obt = sorted([arr[l][1],arr[r][1]])
            break
        elif(result>target):
            r-=1
        else:
            l+=1

    # Write your solution here.
    # Print the two indices (space-separated) whose values sum to target.
    print(obt)

if __name__ == "__main__":
    main()
