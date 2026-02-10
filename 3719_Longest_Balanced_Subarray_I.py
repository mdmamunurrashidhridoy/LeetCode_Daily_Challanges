"""
3719. Longest Balanced Subarray I

A subarray is called "balanced" if:

    Number of distinct even numbers
        ==
    Number of distinct odd numbers

Goal:
Return the length of the longest balanced subarray.

Approach:
- Use two nested loops to generate all subarrays.
- For each subarray, maintain:
    - a set of distinct even numbers
    - a set of distinct odd numbers
- If both sets have equal size, update the maximum length.

Time Complexity:
O(n²) since we check all subarrays.
Works efficiently for n ≤ 1500.
"""


def longest_balanced_subarray(nums):
    max_length = 0
    n = len(nums)

    # Try every starting index of subarray
    for i in range(n):

        # Sets to store distinct evens and odds in current subarray
        even_set = set()
        odd_set = set()

        # Expand subarray from i to j
        for j in range(i, n):

            # Add current element nums[j] into correct set
            if nums[j] % 2 == 0:
                even_set.add(nums[j])
            else:
                odd_set.add(nums[j])

            # Check balanced condition
            if len(even_set) == len(odd_set):
                max_length = max(max_length, j - i + 1)

    return max_length


# -------------------------------
# Driver Code (User Input Support)
# -------------------------------
if __name__ == "__main__":
    print("Enter array elements separated by space:")
    nums = list(map(int, input().split(',')))

    result = longest_balanced_subarray(nums)
    print("\nLongest Balanced Subarray Length:", result)
