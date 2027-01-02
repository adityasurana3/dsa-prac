import string
from collections import deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        if endWord not in wordList:
            return 0
        alphabet = string.ascii_lowercase
        wordSet = set(wordList)
        queue = deque()
        queue.append((beginWord, 1))
        if beginWord in wordSet:
            wordSet.remove(beginWord)
        while len(queue) != 0:
            curr_word, level = queue.popleft()
            if curr_word == endWord:
                return level
            for i in range(len(curr_word)):
                for ch in alphabet:
                    if ch == curr_word[i]:
                        continue
                    new_word = curr_word[:i] + ch + curr_word[i + 1 :]
                    if new_word not in wordSet:
                        continue
                    queue.append((new_word, level + 1))
                    wordSet.remove(new_word)
        return 0


beginWord = "hit"
endWord = "cog"
wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
result = Solution().ladderLength(beginWord, endWord, wordList)
print(result)
