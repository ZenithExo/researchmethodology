def calculate_mean(numbers):
    if not numbers:
        raise ValueError("Cannot calculate mean of an empty list.")
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    print(f"Data: {data}")
    print(f"Mean: {calculate_mean(data)}")