class Solution:
    def countValidWords(self, sentence: str) -> int:

        words = sentence.split()
        count = 0

        for word in words:
            hyphen = 0
            valid = True

            for i, ch in enumerate(word):

                if ch.isdigit():
                    valid = False

                elif ch == '-':
                    hyphen += 1

                    if hyphen > 1:
                        valid = False

                    if i == 0 or i == len(word) - 1:
                        valid = False
                    elif not (word[i-1].islower() and word[i+1].islower()):
                        valid = False

                elif ch in "!,.":
                    if i != len(word) - 1:
                        valid = False

                elif not ('a' <= ch <= 'z'):
                    valid = False

            if valid:
                count += 1

        return count

