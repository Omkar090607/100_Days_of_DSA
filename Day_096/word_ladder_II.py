
from collections import defaultdict, deque
from typing import List

class Solution:
    def findLadders(
        self,
        beginWord: str,
        endWord: str,
        wordList: List[str]
    ) -> List[List[str]]:

        result = []

        wordSet = set(wordList)

        if endWord not in wordSet:
            return result

        # Store all shortest parents
        parents = defaultdict(list)

        queue = deque([beginWord])

        visited = {beginWord}

        found = False

        # ---------------- BFS ----------------
        while queue and not found:

            levelVisited = set()

            for _ in range(len(queue)):

                word = queue.popleft()

                for i in range(len(word)):

                    for ch in 'abcdefghijklmnopqrstuvwxyz':

                        if ch == word[i]:
                            continue

                        nextWord = (
                            word[:i] + ch + word[i + 1:]
                        )

                        if nextWord not in wordSet:
                            continue

                        if nextWord not in visited:

                            parents[nextWord].append(word)

                            if nextWord not in levelVisited:
                                queue.append(nextWord)
                                levelVisited.add(nextWord)

                            if nextWord == endWord:
                                found = True

            # Mark visited after completing the level
            visited.update(levelVisited)

        if not found:
            return result

        # ---------------- DFS ----------------
        def dfs(word, path):

            if word == beginWord:
                result.append(path[::-1])
                return

            for parent in parents[word]:

                path.append(parent)

                dfs(parent, path)

                # Backtracking
                path.pop()

        dfs(endWord, [endWord])

        return result
