from collections import defaultdict
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        hs = defaultdict(int)

        for num in hand:
            hs[num] += 1
        
        hand.sort()
        need = len(hand) // groupSize
        total = 0
        for i in range(len(hand)):
            if hs[hand[i]] == 0:
                continue
            
            start = hand[i]
            count = 0
            for j in range(groupSize):
                
                if start in hs and hs[start] > 0:
                    hs[start] -= 1
                    count += 1
                else:
                    break

                start += 1

            if count == groupSize:
                total += 1

            if need == total and all(x == 0 for x in hs.values()):
                return True

        return False

        