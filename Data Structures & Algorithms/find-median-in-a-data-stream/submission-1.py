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
            left = 0
            right = len(self.sp) - 1
            while left < right:
                left += 1
                right -= 1
            return (self.sp[left] + self.sp[right]) / 2
        