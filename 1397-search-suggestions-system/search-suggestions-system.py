
from bisect import bisect_left

class Solution:
    def suggestedProducts(self, products, searchWord):

        products.sort()

        result = []
        prefix = ""

        for char in searchWord:

            prefix += char

            index = bisect_left(products, prefix)

            suggestions = []

            for i in range(index, min(index + 3, len(products))):

                if products[i].startswith(prefix):
                    suggestions.append(products[i])
                else:
                    break

            result.append(suggestions)

        return result
