from typing import Literal

class Solution:
    def trafficSignalColor(self, timer: int) -> Literal["Green", "Orange", "Red", "Invalid"]:
        """
        Determine traffic signal state from timer.
        """
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"