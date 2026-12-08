class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        first_elem = float("-inf")
        second_elem = float("-inf")
        third_elem = float("-inf")
        for i, triple in enumerate(triplets):
            if triple[0] > target[0] or triple[1] > target[1] or triple[2] > target[2]:
                continue
            first_elem = max(first_elem, triple[0])
            second_elem = max(second_elem, triple[1])
            third_elem = max(third_elem, triple[2])
        
        return True if (
            first_elem == target[0] and
            second_elem == target[1] and
            third_elem == target[2]
        ) else False
            