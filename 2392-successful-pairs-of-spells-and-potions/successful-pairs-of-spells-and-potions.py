from bisect import bisect_left

class Solution:
    def successfulPairs(self, spells, potions, success):

        potions.sort()

        pairs = []

        for spell in spells:

            required = (success + spell - 1) // spell

            index = bisect_left(potions, required)

            count = len(potions) - index

            pairs.append(count)

        return pairs