from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:

        if not words:
            return []

        word_len = len(words[0])
        word_count = len(words)
        total_len = word_len * word_count

        if len(s) < total_len:
            return []

        word_freq = Counter(words)
        result = []

        for i in range(word_len):

            left = i
            right = i
            seen = Counter()
            count = 0

            while right + word_len <= len(s):

                word = s[right:right + word_len]
                right += word_len

                if word not in word_freq:
                    seen.clear()
                    count = 0
                    left = right

                else:
                    seen[word] += 1
                    count += 1

                    while seen[word] > word_freq[word]:
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        count -= 1
                        left += word_len

                    if count == word_count:
                        result.append(left)

        return result