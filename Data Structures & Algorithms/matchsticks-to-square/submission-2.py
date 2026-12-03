class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        # length of matchsticks
        # use a square with all of them
        # can't break any stick
        # each stick has to be used one time
        # you can make a square of any size
        # e.g [1,3,4,2,2,4] - can use [2,2] one side, [4] one side, [4] one side [1,3] one side
        # basically, sum all and divide by 4, remainder should be 0
        # can this be solved via smaller problems
        # length < 4 - can't make it, you need 4 sticks
        # at each stick, you may choose which side to assign it to
        # f(i)
        total = sum(matchsticks)
        if total % 4 != 0:
            return False
        
        target = total / 4
        sides = [0,0,0,0]
        def f(i):
            if i == len(matchsticks):
                return len(set(sides)) == 1

            # try adding to each side
            result = False
            seen = set()
            for j, side in enumerate(sides):
                if side in seen:
                    continue
                if sides[j] + matchsticks[i] <= target:
                    sides[j] += matchsticks[i]
                    result = result or f(i+1)
                    if result == True:
                        return True
                    sides[j] -= matchsticks[i]
                    seen.add(side)

            return result

        return f(0)

            