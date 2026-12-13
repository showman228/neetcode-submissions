class MedianFinder:

    def __init__(self):
        self.sp: list[int] = []

    def addNum(self, num: int) -> None:
        self.sp.append(num)
        self.sp = sorted(self.sp)

    def findMedian(self) -> float:
        if len(self.sp) % 2 != 0:
            mid = len(self.sp) // 2
            return self.sp[mid]
        else:
            left = len(self.sp) // 2
            right = len(self.sp) // 2 + 1
            return (left + right) / 2
        