#include <bits/stdc++.h>
using namespace std;

class Cashier {
private:
    int n;                     // every n-th customer receives a discount
    int discount;              // discount percentage
    int cnt;                   // number of customers served so far
    unordered_map<int, int> price; // productId -> unit price

public:
    // Constructor: O(p) where p = products.size()
    Cashier(int n_, int discount_, vector<int> products, vector<int> prices)
        : n(n_), discount(discount_), cnt(0) {
        for (size_t i = 0; i < products.size(); ++i) {
            price[products[i]] = prices[i];
        }
    }

    // Compute bill for one customer: O(k) where k = product.size()
    double getBill(vector<int> product, vector<int> amount) {
        double total = 0.0;
        for (size_t i = 0; i < product.size(); ++i) {
            total += static_cast<double>(amount[i]) * price[product[i]];
        }
        ++cnt;
        if (cnt % n == 0) {
            total *= (100 - discount) / 100.0;
        }
        return total;
    }
};