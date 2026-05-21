class Employee:
    """Main employee class with basic attributes and methods"""
    
    def __init__(self, name, salary):
        self.name = name
        # Ensure salary is not negative
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self.salary = salary
    
    def show_info(self):
        """Display employee's name and salary"""
        print(f"Name: {self.name}, Salary: ${self.salary}")
    
    def work(self):
        """Display that employee is working"""
        print("Employee is working")
    
    def raise_salary(self, amount):
        """Increase employee's salary by the given amount"""
        if amount < 0:
            raise ValueError("Raise amount cannot be negative")
        self.salary += amount
        print(f"{self.name}'s salary increased by ${amount}. New salary: ${self.salary}")


class Developer(Employee):
    """Developer class that inherits from Employee"""
    
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language
    
    def work(self):
        """Override work method to show developer is coding"""
        print("Developer is coding")
    
    def code(self):
        """Display that developer is writing code"""
        print("Writing code...")


class Designer(Employee):
    """Designer class that inherits from Employee"""
    
    def __init__(self, name, salary, design_tool):
        super().__init__(name, salary)
        self.design_tool = design_tool
    
    def work(self):
        """Override work method to show designer is designing"""
        print("Designer is designing")
    
    def create_design(self):
        """Display that designer is creating design"""
        print("Creating design...")


# Main program
if __name__ == "__main__":
    # Create Developer objects
    developer1 = Developer("John Smith", 5000, "Python")
    
    # Create Designer objects
    designer1 = Designer("Sarah Johnson", 4500, "Figma")
    
    print("=" * 50)
    print("DEVELOPER INFORMATION AND ACTIONS")
    print("=" * 50)
    developer1.show_info()
    developer1.work()
    developer1.code()
    
    print("\n" + "=" * 50)
    print("DESIGNER INFORMATION AND ACTIONS")
    print("=" * 50)
    designer1.show_info()
    designer1.work()
    designer1.create_design()
    
    print("\n" + "=" * 50)
    print("TESTING RAISE_SALARY METHOD")
    print("=" * 50)
    developer1.raise_salary(1000)
    designer1.raise_salary(500)
