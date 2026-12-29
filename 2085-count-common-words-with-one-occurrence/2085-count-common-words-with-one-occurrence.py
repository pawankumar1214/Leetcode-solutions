class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        count1 = Counter(words1)
        count2 = Counter(words2)

        common_single_occurrence_count = 0
        for word in count1:
            if count1[word] == 1 and count2[word] == 1:
                common_single_occurrence_count += 1
        return common_single_occurrence_count