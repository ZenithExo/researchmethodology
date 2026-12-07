def calculate_median(numbers):
    if not numbers:
        raise ValueError("Cannot calculate median of an empty list.")
    
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    
    # If odd, return the middle element; if even, return the average of the two middle elements
    if n % 2 == 1:
        return sorted_nums[mid]
    else:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2

if __name__ == "__main__":
    data = [12, 3, 5, 7, 19, 2]
    print(f"Data: {data}")
    print(f"Median: {calculate_median(data)}")