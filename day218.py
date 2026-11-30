# day218 - Cashier (LeetCode 1357)

class Cashier:
    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product, amount):
        self.count += 1
        bill = 0

        for i in range(len(product)):
            bill += self.price_map[product[i]] * amount[i]

        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return float(bill)


# User-input program
n = int(input("Enter n (discount every nth customer): "))
discount = int(input("Enter discount percentage: "))

products = list(map(int, input("Enter product IDs: ").split()))
prices = list(map(int, input("Enter prices: ").split()))

cashier = Cashier(n, discount, products, prices)

calls = int(input("Enter number of customers: "))

for _ in range(calls):
    product = list(map(int, input("Enter purchased product IDs: ").split()))
    amount = list(map(int, input("Enter quantities: ").split()))
    print("Bill:", cashier.getBill(product, amount))
