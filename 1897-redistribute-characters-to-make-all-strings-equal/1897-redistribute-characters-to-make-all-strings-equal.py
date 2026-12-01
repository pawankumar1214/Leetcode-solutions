class Solution:
    def makeEqual(self, words: list[str]) -> bool:
        total_count = Counter()
        for word in words:
            total_count += Counter(word)
        
        n = len(words)
        for count in total_count.values():
            if count % n != 0:
                return False
        return True