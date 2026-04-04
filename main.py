class Category:

    def __init__(self, name) -> None:
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)


    def check_funds(self, amount):
        return amount <= self.get_balance()

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transter from {self.name}')
            return True
        return False
    
    def __str__(self) -> str:
        
        title = f'{self.name:*^30}\n'

        items = ""
        for entry in self.ledger:
            desc = entry["description"][:23]
            amt = f"{entry['amount']:.2f}"
            items += f"{desc:<23}{amt:>7}\n"

        # Total line
        total = f"Total: {self.get_balance():.2f}"
        return title + items + total


def create_spend_chart(categories):

    spends = []
    for cat in categories:
        spent = sum(-item["amount"] for item in cat.ledger if item["amount"] < 0)
        spends.append(spent)
    total_spent = sum(spends)

    percentages = [int((s / total_spent) * 100) // 10 * 10 for s in spends]
  
    chart = "Percentage spent by category\n"

    for i in range(100, -1, -10):
        chart += f"{i:>3}|"
        for p in percentages:
            chart += " o " if p >= i else "   "
        chart += " \n"

    chart += "    -" + "---" * len(categories) + "\n"

    max_len = max(len(cat.name) for cat in categories)
    for i in range(max_len):
        chart += "     "
        for cat in categories:
            chart += f"{cat.name[i]}  " if i < len(cat.name) else "   "
        chart += "\n"

    return chart.rstrip("\n")

    
food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(120.15, 'groceries')
food.withdraw(105.89, 'restaurant and more food for dessert')

clothing = Category('Clothing')
clothing.deposit(1500, 'initial deposit')
clothing.withdraw(250, 'Polo T-Shirt')
clothing.withdraw(700, 'Danim Jean')
clothing.withdraw(300, 'Belavita Perfume')
food.transfer(150, clothing)

books = Category('Books')
books.deposit(1500, 'inital deposit')
books.withdraw(550, 'Fluent Python')
books.withdraw(250, 'Leaning Ubuntu servers')
books.withdraw(350, 'It ends with us')

print(clothing)
print(food)
print(books)

print(create_spend_chart([food,clothing, books]))

