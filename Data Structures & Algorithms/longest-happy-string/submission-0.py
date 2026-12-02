class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        h = [
            (-count, letter) for count, letter in [(a, 'a'), (b, 'b'), (c, 'c')] if count > 0
        ]
        heapq.heapify(h)
        # -------- ok, easy
        # s only contains the letters 'a', 'b', and 'c'. 
        # --------- when appending string, check if res -1 -2 == next letter
        # s does not contain any of "aaa", "bbb", or "ccc" as a substring.
        # -------- ok, easy by using (a,b,c) as cost
        # s contains at most a occurrences of the letter 'a'.
        # s contains at most b occurrences of the letter 'b'.
        # s contains at most c occurrences of the letter 'c'.
        res = []
        while h:
            count, letter = heapq.heappop(h) 
            if res[-2:] == [letter, letter]:
                # can't use this letter now
                if not h:
                    break

                alternative = heapq.heappop(h) 
                # put back in q
                heapq.heappush(h, (count, letter))
                count, letter = alternative
            
            res.append(letter)
            count += 1

            if count < 0:
                heapq.heappush(h, (count, letter))
           
        return ''.join(res)