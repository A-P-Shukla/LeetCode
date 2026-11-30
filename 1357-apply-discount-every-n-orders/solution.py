from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]) -> None:
        """
        O(p) construction where p = len(products)
        """
        self.n = n                    # every n-th customer gets discount
        self.discount = discount      # discount percentage
        self.cnt = 0                  # customers served so far
        self.price = {pid: pr for pid, pr in zip(products, prices)}  # hash map

    def getBill(self, product: List[int], amount: List[int]) -> float:
        """
        O(k) where k = len(product)
        """
        total = 0.0
        for pid, amt in zip(product, amount):
            total += amt * self.price[pid]
        self.cnt += 1
        if self.cnt % self.n == 0:
            total *= (100 - self.discount) / 100.0
        return total