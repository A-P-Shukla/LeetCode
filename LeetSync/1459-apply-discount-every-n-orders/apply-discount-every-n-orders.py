class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]) -> None:
       
        self.n = n                    
        self.discount = discount     
        self.cnt = 0                  
        self.price = {pid: pr for pid, pr in zip(products, prices)} 

    def getBill(self, product: List[int], amount: List[int]) -> float:
        
        total = 0.0
        for pid, amt in zip(product, amount):
            total += amt * self.price[pid]
        self.cnt += 1
        if self.cnt % self.n == 0:
            total *= (100 - self.discount) / 100.0
        return total