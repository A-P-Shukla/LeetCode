from typing import List


class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
        lost_map: dict[int, int] = {}

        for match in matches:
            loser = match[1]
            lost_map[loser] = lost_map.get(loser, 0) + 1

        not_lost = []
        lost_once = []

        for match in matches:
            winner = match[0]
            loser = match[1]

            if winner not in lost_map:
                not_lost.append(winner)
                lost_map[winner] = 2

            if lost_map[loser] == 1:
                lost_once.append(loser)

        not_lost.sort()
        lost_once.sort()

        return [not_lost, lost_once]
