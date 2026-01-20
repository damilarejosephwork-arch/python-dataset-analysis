# DATASET MANAGEMENT SYSTEM - SIMPLE VERSION
print("=" * 40)
print("DATASET MANAGEMENT SYSTEM")
print("=" * 40)

# PART 1: Load data
print("\n[1] LOADING DATA...")
numbers = []

try:
    file = open('data.txt', 'r')
    for line in file:
        line = line.strip()
        if line:
            try:
                numbers.append(float(line))
            except:
                print(f"  Skipped: '{line}' - not a number")
    file.close()
    print(f"  ✓ Loaded {len(numbers)} numbers: {numbers}")
except:
    print("  Error loading data.txt")

# PART 2: Calculations
print("\n[2] CALCULATIONS...")
if numbers:
    # Total
    total = 0
    for num in numbers:
        total = total + num
    
    # Average
    average = total / len(numbers)
    
    # Minimum
    min_num = numbers[0]
    for num in numbers:
        if num < min_num:
            min_num = num
    
    # Maximum
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    
    print(f"  Total: {total}")
    print(f"  Average: {average:.2f}")
    print(f"  Minimum: {min_num}")
    print(f"  Maximum: {max_num}")

# PART 3: Performance
print("\n[3] PERFORMANCE CHECK...")
if numbers:
    if average > 80:
        print("  ✓ High Performance")
        performance = "High Performance"
    else:
        print("  ⚠ Needs Improvement")
        performance = "Needs Improvement"

# PART 4: Categories
print("\n[4] CATEGORIES...")
categories = []
try:
    file = open('categories.txt', 'r')
    for line in file:
        line = line.strip()
        if line:
            categories.append(line)
    file.close()
    
    # Use set for unique values
    unique_cats = set(categories)
    
    print(f"  Total: {len(categories)} categories")
    print(f"  Unique: {len(unique_cats)} categories")
    
    if unique_cats:
        print("  List:", ", ".join(unique_cats))
        
except:
    print("  Error loading categories.txt")

# PART 5: Save report
print("\n[5] SAVING REPORT...")
try:
    report_file = open('report.txt', 'w')
    report_file.write("ASSIGNMENT REPORT\n")
    report_file.write("================\n\n")
    
    report_file.write("Numbers analyzed:\n")
    for num in numbers:
        report_file.write(f"  {num}\n")
    
    report_file.write(f"\nTotal: {total}\n")
    report_file.write(f"Average: {average:.2f}\n")
    report_file.write(f"Minimum: {min_num}\n")
    report_file.write(f"Maximum: {max_num}\n")
    report_file.write(f"Performance: {performance}\n\n")
    
    report_file.write(f"Unique categories: {len(unique_cats)}\n")
    for cat in unique_cats:
        report_file.write(f"  • {cat}\n")
    
    report_file.close()
    print("  ✓ Report saved as 'report.txt'")
    
except:
    print("  Error saving report")

print("\n" + "=" * 40)
print("ASSIGNMENT COMPLETE!")
print("=" * 40)

input("\nPress Enter to exit...")