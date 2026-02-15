# parking_system

# Base Class (Encapsulation)


class ParkingPass:
    def __init__(self, pass_id, price):
        self.__pass_id = pass_id        # private variable
        self.__price = price

    # getter methods (Encapsulation)
    def get_pass_id(self):
        return self.__pass_id

    def get_price(self):
        return self.__price

    # Polymorphism method (will be overridden)
    def get_pass_type(self):
        return "General Pass"


# Derived Classes (Inheritance)


class WeeklyPass(ParkingPass):
    def __init__(self, pass_id):
        super().__init__(pass_id, 50)

    def get_pass_type(self):
        return "Weekly Pass"


class MonthlyPass(ParkingPass):
    def __init__(self, pass_id):
        super().__init__(pass_id, 180)

    def get_pass_type(self):
        return "Monthly Pass"


class SingleEntryPass(ParkingPass):
    def __init__(self, pass_id):
        super().__init__(pass_id, 10)

    def get_pass_type(self):
        return "Single Entry Pass"


# Parking Management System Class


class ParkingSystem:

    def __init__(self):
        self.passes = []   # list (array concept)

        # dictionary for report
        self.sales_report = {
            "Weekly Pass": 0,
            "Monthly Pass": 0,
            "Single Entry Pass": 0
        }

    # Add pass (Modularity and Reusability)
    def add_pass(self, parking_pass):
        self.passes.append(parking_pass)
        pass_type = parking_pass.get_pass_type()
        self.sales_report[pass_type] += 1

    # Generate report
    def generate_report(self):

        print("\n===== SALES REPORT =====")

        total_revenue = 0

        # nested loop example
        for pass_type in self.sales_report:

            count = self.sales_report[pass_type]
            print(f"{pass_type} Sold: {count}")

            # calculate revenue using nested loop
            for p in self.passes:
                if p.get_pass_type() == pass_type:
                    total_revenue += p.get_price()

        print("------------------------")
        print("Total Passes Sold:", len(self.passes))
        print("Total Revenue: $", total_revenue)



# Console Interface


def main():

    system = ParkingSystem()

    while True:

        print("\n===== Parking System Menu =====")
        print("1. Buy Weekly Pass")
        print("2. Buy Monthly Pass")
        print("3. Buy Single Entry Pass")
        print("4. Generate Sales Report")
        print("5. Exit")

        try:
            choice = int(input("Enter choice: "))

            if choice == 1:
                pass_id = input("Enter Pass ID: ")
                system.add_pass(WeeklyPass(pass_id))
                print("Weekly pass added successfully.")

            elif choice == 2:
                pass_id = input("Enter Pass ID: ")
                system.add_pass(MonthlyPass(pass_id))
                print("Monthly pass added successfully.")

            elif choice == 3:
                pass_id = input("Enter Pass ID: ")
                system.add_pass(SingleEntryPass(pass_id))
                print("Single entry pass added successfully.")

            elif choice == 4:
                system.generate_report()

            elif choice == 5:
                print("Exiting system.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Error: Please enter a valid number.")


# Run the program
if __name__ == "__main__":
    main()
