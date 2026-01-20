# ============================================
# DATASET MANAGEMENT AND BASIC ANALYSIS SYSTEM
# COMPLETE SOLUTION WITH ALL REQUIREMENTS
# ============================================

print("=" * 60)
print("DATASET MANAGEMENT SYSTEM - COMPLETE VERSION")
print("=" * 60)

# ============================================
# TASK 7: OBJECT-ORIENTED PROGRAMMING (CLASS)
# ============================================
class DataSet:
    """Class for dataset management and analysis"""
    
    def __init__(self):
        """Initialize the dataset"""
        self.numbers = []      # For numerical data
        self.categories = []   # For categorical data
        self.results = {}      # For storing results
    
    # ============================================
    # TASK 1 & 2: FILE HANDLING WITH ERROR HANDLING
    # ============================================
    def load_data(self, num_file, cat_file=None):
        """
        Load data from files with error handling
        
        Args:
            num_file: File with numerical data
            cat_file: File with categorical data (optional)
        """
        print("\n[1] LOADING DATA...")
        print("-" * 40)
        
        # TASK 2a: Handle missing file
        try:
            # TASK 1a: Read numerical data file
            with open(num_file, 'r') as file:
                lines = file.readlines()
                
                # TASK 2b: Check if file is empty
                if not lines:
                    print(f"  Warning: '{num_file}' is empty")
                    return False
                
                # TASK 1b: Store data in appropriate variable (list)
                for line in lines:
                    line = line.strip()
                    if line:
                        try:
                            # Convert to number and store
                            self.numbers.append(float(line))
                        except ValueError:
                            # TASK 2b: Handle invalid values
                            print(f"  Warning: Skipping invalid value '{line}'")
            
            print(f"  ✓ Numerical data: Loaded {len(self.numbers)} values")
            
            # Load categorical data if file provided
            if cat_file:
                try:
                    with open(cat_file, 'r') as file:
                        for line in file:
                            line = line.strip()
                            if line:
                                self.categories.append(line)
                    
                    print(f"  ✓ Categorical data: Loaded {len(self.categories)} values")
                    
                except FileNotFoundError:
                    print(f"  Warning: '{cat_file}' not found")
            
            return True
            
        except FileNotFoundError:
            # TASK 2a: Handle file not found
            print(f"  ERROR: File '{num_file}' not found!")
            print("  Please create the file with numerical data.")
            return False
    
    # ============================================
    # TASK 3: FUNCTIONS FOR CALCULATIONS
    # ============================================
    def calculate_total(self, data):
        """Calculate total of numbers"""
        total = 0
        for value in data:
            total = total + value  # Using + operator
        return total
    
    def calculate_average(self, data):
        """Calculate average of numbers"""
        if not data:
            return 0
        total = self.calculate_total(data)
        count = len(data)  # Counting data points
        return total / count  # Using / operator
    
    def find_minimum(self, data):
        """Find minimum value"""
        if not data:
            return 0
        
        minimum = data[0]
        for value in data[1:]:
            if value < minimum:  # Using comparison
                minimum = value
        return minimum
    
    def find_maximum(self, data):
        """Find maximum value"""
        if not data:
            return 0
        
        maximum = data[0]
        for value in data[1:]:
            if value > maximum:  # Using comparison
                maximum = value
        return maximum
    
    # ============================================
    # TASK 7: CALCULATE STATISTICS METHOD
    # ============================================
    def calculate_statistics(self):
        """Calculate all statistics for the dataset"""
        print("\n[2] CALCULATING STATISTICS...")
        print("-" * 40)
        
        if not self.numbers:
            print("  No data to analyze!")
            return
        
        # TASK 4: Using loops and operators
        # Using our functions (TASK 3)
        total = self.calculate_total(self.numbers)
        average = self.calculate_average(self.numbers)
        minimum = self.find_minimum(self.numbers)
        maximum = self.find_maximum(self.numbers)
        
        # Store results
        self.results = {
            'total': total,
            'average': average,
            'minimum': minimum,
            'maximum': maximum,
            'count': len(self.numbers)
        }
        
        # Display calculations
        print(f"  • Total: {total}")
        print(f"  • Average: {average:.2f}")
        print(f"  • Minimum: {minimum}")
        print(f"  • Maximum: {maximum}")
    
    # ============================================
    # TASK 5: CONDITIONAL STATEMENTS
    # ============================================
    def check_performance(self, threshold=80.0):
        """Check performance based on average"""
        print("\n[3] PERFORMANCE EVALUATION...")
        print("-" * 40)
        
        if 'average' not in self.results:
            print("  No average calculated yet!")
            return
        
        average = self.results['average']
        
        # TASK 5: Conditional statement
        if average > threshold:
            performance = "High Performance"
            print(f"  ✓ {performance} (Average: {average:.2f} > {threshold})")
        else:
            performance = "Needs Improvement"
            print(f"  ⚠ {performance} (Average: {average:.2f} ≤ {threshold})")
        
        self.results['performance'] = performance
        self.results['threshold'] = threshold
    
    # ============================================
    # TASK 6: SETS FOR UNIQUE CATEGORIES
    # ============================================
    def analyze_categories(self):
        """Analyze categorical data using sets"""
        print("\n[4] ANALYZING CATEGORIES...")
        print("-" * 40)
        
        if not self.categories:
            print("  No categorical data loaded")
            return
        
        # TASK 6a: Extract unique values using set
        unique_categories = set(self.categories)
        
        # TASK 6b: Display number of unique categories
        print(f"  • Total entries: {len(self.categories)}")
        print(f"  • Unique categories: {len(unique_categories)}")
        
        # Display unique categories
        if unique_categories:
            print("\n  List of unique categories:")
            for i, category in enumerate(sorted(unique_categories), 1):
                print(f"    {i}. {category}")
        
        self.results['unique_categories'] = list(unique_categories)
        self.results['unique_count'] = len(unique_categories)
    
    # ============================================
    # TASK 7: DISPLAY RESULTS METHOD
    # ============================================
    def display_results(self):
        """Display all analysis results"""
        print("\n[5] FINAL RESULTS SUMMARY")
        print("-" * 40)
        
        if not self.results:
            print("  No results to display!")
            return
        
        print("  NUMERICAL ANALYSIS:")
        print(f"    Data points: {self.results.get('count', 0)}")
        print(f"    Total: {self.results.get('total', 0):.2f}")
        print(f"    Average: {self.results.get('average', 0):.2f}")
        print(f"    Minimum: {self.results.get('minimum', 0):.2f}")
        print(f"    Maximum: {self.results.get('maximum', 0):.2f}")
        print(f"    Performance: {self.results.get('performance', 'N/A')}")
        
        if 'unique_count' in self.results:
            print("\n  CATEGORICAL ANALYSIS:")
            print(f"    Unique categories: {self.results['unique_count']}")
    
    # ============================================
    # TASK 8: SAVING RESULTS TO FILE
    # ============================================
    def save_report(self, filename="analysis_report.txt"):
        """Save analysis results to a report file"""
        print("\n[6] SAVING REPORT...")
        print("-" * 40)
        
        try:
            with open(filename, 'w') as file:
                file.write("DATASET ANALYSIS REPORT\n")
                file.write("=" * 50 + "\n\n")
                
                file.write("NUMERICAL DATA ANALYSIS\n")
                file.write("-" * 30 + "\n")
                file.write(f"Data Points Analyzed: {self.results.get('count', 0)}\n")
                file.write(f"Total Sum: {self.results.get('total', 0):.2f}\n")
                file.write(f"Average: {self.results.get('average', 0):.2f}\n")
                file.write(f"Minimum: {self.results.get('minimum', 0):.2f}\n")
                file.write(f"Maximum: {self.results.get('maximum', 0):.2f}\n")
                file.write(f"Performance Status: {self.results.get('performance', 'N/A')}\n")
                file.write(f"Threshold Used: {self.results.get('threshold', 80.0)}\n\n")
                
                if 'unique_count' in self.results:
                    file.write("CATEGORICAL DATA ANALYSIS\n")
                    file.write("-" * 30 + "\n")
                    file.write(f"Unique Categories Found: {self.results['unique_count']}\n")
                    file.write("List of Categories:\n")
                    for category in self.results.get('unique_categories', []):
                        file.write(f"  • {category}\n")
                
                file.write("\n" + "=" * 50 + "\n")
                file.write("Report generated successfully!\n")
            
            print(f"  ✓ Report saved as '{filename}'")
            
        except Exception as e:
            print(f"  Error saving report: {e}")


# ============================================
# MAIN PROGRAM EXECUTION
# ============================================

def main():
    """Main function to run the analysis"""
    
    # TASK 7b: Create an object of DataSet class
    print("\nCreating DataSet object...")
    dataset = DataSet()
    
    # Load data
    success = dataset.load_data('data.txt', 'categories.txt')
    
    if not success:
        print("\nCannot proceed without data. Exiting...")
        return
    
    # Calculate statistics
    dataset.calculate_statistics()
    
    # Check performance
    dataset.check_performance(threshold=80.0)
    
    # Analyze categories
    dataset.analyze_categories()
    
    # Display results
    dataset.display_results()
    
    # Save report
    dataset.save_report("final_report.txt")
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE! Check 'final_report.txt' for results.")
    print("=" * 60)

# Run the program
if __name__ == "__main__":
    main()
    
    # Keep window open
    input("\nPress Enter to exit...")