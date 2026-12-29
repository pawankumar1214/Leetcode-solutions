class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        def countAtMost(k):
            vowels = set('aeiou')
            count = 0
            left = 0
            freq = {}

            for right in range(len(word)):

                if word[right] not in vowels:
                    freq.clear()
                    left = right + 1
                    continue
                
                freq[word[right]] = freq.get(word[right], 0) + 1

                while len(freq) > k:
                    freq[word[left]] -= 1
                    if freq[word[left]] == 0:
                        del freq[word[left]]
                    left += 1
                
                count += right - left + 1

            return count

        return countAtMost(5) - countAtMost(4)