import string
from collections import deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        if endWord not in wordList:
            return 0
        visited = [0] * len(wordList)
        alphabet = string.ascii_lowercase
        queue = deque()
        queue.append((beginWord, 1))
        if beginWord in wordList:
            visited[wordList.index(beginWord)] = 1
        while len(queue) != 0:
            word, number = queue.popleft()
            if word == endWord:
                return number
            new_word_list = list(word)
            for i in range(len(word)):
                letter = new_word_list[i]
                for j in alphabet:
                    new_word_list[i] = j
                    if "".join(new_word_list) not in wordList:
                        continue
                    if visited[wordList.index("".join(new_word_list))] == 1:
                        continue
                    queue.append(("".join(new_word_list), number + 1))
                    visited[wordList.index("".join(new_word_list))] = 1
                new_word_list[i] = letter
        return 0


beginWord = "hit"
endWord = "cog"
wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
result = Solution().ladderLength(beginWord, endWord, wordList)
print(result)
