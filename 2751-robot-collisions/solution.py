class Solution:
    def survivedRobotsHealths(self, positions: list[int], healths: list[int], directions: str) -> list[int]:
        n = len(positions)
        # Sort indices by position to process robots left to right
        indices = sorted(range(n), key=lambda i: positions[i])

        stack: list[int] = []  # indices of right-moving robots
        destroyed = [False] * n

        for i in indices:
            if directions[i] == 'R':
                stack.append(i)
            else:
                # Left-moving robot: resolve collisions with right-moving robots
                while stack and healths[i] > 0:
                    top = stack[-1]
                    if healths[top] < healths[i]:
                        # Left robot wins
                        destroyed[top] = True
                        stack.pop()
                        healths[i] -= 1
                    elif healths[top] > healths[i]:
                        # Right robot wins
                        destroyed[i] = True
                        healths[top] -= 1
                        healths[i] = 0
                    else:
                        # Both destroyed
                        destroyed[top] = True
                        destroyed[i] = True
                        stack.pop()
                        healths[i] = 0

        return [healths[i] for i in range(n) if not destroyed[i]]
