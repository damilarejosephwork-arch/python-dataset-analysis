# SIMPLE VERSION (Non-OOP)
print("SIMPLE VERSION - All requirements in one file")

# Task 1 & 2: File handling with error handling
def load_file(filename):
    data = []
    try:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        data.append(float(line))
                    except:
                        print(f"Invalid: {line}")
        return data
    except FileNotFoundError:
        print(f"File {filename} not found!")
        return []

# Task 3: Functions
def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total

def get_avg(nums):
    return get_total(nums) / len(nums) if nums else 0

def get_min(nums):
    return min(nums) if nums else 0

def get_max(nums):
    return max(nums) if nums else 0

# Task 6: Sets for categories
def get_unique_categories():
    try:
        with open('categories.txt', 'r') as f:
            cats = [line.strip() for line in f if line.strip()]
        return set(cats)
    except:
        return set()

# Main program
numbers = load_file('data.txt')
if numbers:
    print(f"Data: {numbers}")
    
    # Calculations
    total = get_total(numbers)
    avg = get_avg(numbers)
    mn = get_min(numbers)
    mx = get_max(numbers)
    
    print(f"Total: {total}")
    print(f"Average: {avg:.2f}")
    print(f"Min: {mn}, Max: {mx}")
    
    # Performance check
    if avg > 80:
        print("High Performance")
    else:
        print("Needs Improvement")

# Unique categories
unique = get_unique_categories()
print(f"Unique categories: {len(unique)}")
print(f"List: {unique}")

# Save report
with open('simple_report.txt', 'w') as f:
    f.write(f"Total: {total}\nAverage: {avg}\nUnique: {len(unique)}")

print("Report saved!")