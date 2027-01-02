from collections import deque
import string


class Solution:
    def findLadders(
        self, beginWord: str, endWord: str, wordList: list[str]
    ) -> list[list[str]]:
        wordSet = set(wordList)
        queue = deque()
        if endWord not in wordSet:
            return []
        alphabets = string.ascii_lowercase
        result = []
        queue.append([beginWord])
        while len(queue) != 0:
            level = len(queue)
            choosen_word = set()
            for _ in range(level):
                sequence = queue.popleft()
                last_word = sequence[-1]
                if last_word == endWord:
                    result.append(sequence)
                    continue

                for i in range(len(last_word)):
                    for ch in alphabets:
                        if ch == last_word[i]:
                            continue
                        new_word = last_word[:i] + ch + last_word[i + 1 :]
                        if new_word in wordSet:
                            new_seq = sequence + [new_word]
                            queue.append(new_seq)
                            choosen_word.add(new_word)
            for word in choosen_word:
                wordSet.remove(word)
        return result


beginWord = "hit"
endWord = "cog"
wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
result = Solution().findLadders(beginWord, endWord, wordList)
print(result)
