def calculate_average(numbers):
    if len(numbers) == 0:
        return 0  
    total = sum(numbers)
    return total / len(numbers)
data1 = [10, 20, 30, 40, 50]
data2 = [5, 15]
data3 = []  
print("Average of data1:", calculate_average(data1))
print("Average of data2:", calculate_average(data2))
print("Average of data3:", calculate_average(data3))