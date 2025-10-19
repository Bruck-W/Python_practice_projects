class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = f"{self.name:*^30}\n"
        items = ""
        for item in self.ledger:
            description = item["description"][:23]
            amount = f"{item['amount']:>7.2f}"
            items += f"{description:<23}{amount}\n"
        total = f"Total: {self.get_balance():.2f}"
        return title + items + total


def create_spend_chart(categories):
    # Calculate total withdrawals per category
    spent_amounts = []
    for category in categories:
        total = 0
        for item in category.ledger:
            if item["amount"] < 0:
                total += -item["amount"]
        spent_amounts.append(total)

    total_spent = sum(spent_amounts)

    # Calculate percentage spent per category (rounded down to nearest 10)
    percentages = [(int((spent / total_spent) * 100) // 10) * 10 for spent in spent_amounts]

    # Build chart
    chart = "Percentage spent by category\n"
    for i in range(100, -1, -10):
        line = f"{i:>3}|"
        for percent in percentages:
            line += " o " if percent >= i else "   "
        chart += line + " \n"

    # Separator line
    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    # Build vertical category names
    max_len = max(len(category.name) for category in categories)
    for i in range(max_len):
        line = "     "
        for category in categories:
            if i < len(category.name):
                line += category.name[i] + "  "
            else:
                line += "   "
        if i != max_len - 1:
            chart += line + "\n"
        else:
            chart += line  # No extra newline at the end

    return chart
food = Category("Food")
clothing = Category("Clothing")
auto = Category("Auto")

food.deposit(1000, "initial deposit")
food.withdraw(150.25, "groceries")
food.withdraw(200.75, "restaurant")

clothing.deposit(500, "initial deposit")
clothing.withdraw(50.50, "shirt")
clothing.withdraw(60.00, "pants")

auto.deposit(800, "initial deposit")
auto.withdraw(100.00, "gas")
auto.withdraw(150.00, "repairs")

print(create_spend_chart([food, clothing, auto]))