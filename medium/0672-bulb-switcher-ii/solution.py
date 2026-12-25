class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        bulbs = min(n, 6)
        seen = set()

        for mask in range(16):

            # Count switches pressed an odd number of times
            bits = bin(mask).count('1')

            if bits > presses:
                continue

            # Remaining presses must be even
            if (presses - bits) % 2 != 0:
                continue

            state = []

            for i in range(bulbs):

                light = 1

                # Switch 1: Flip all
                if mask & 1:
                    light ^= 1

                # Switch 2: Flip even positions
                if mask & 2 and (i + 1) % 2 == 0:
                    light ^= 1

                # Switch 3: Flip odd positions
                if mask & 4 and (i + 1) % 2 == 1:
                    light ^= 1

                # Switch 4: Flip positions 1, 4, 7...
                if mask & 8 and (i + 1) % 3 == 1:
                    light ^= 1

                state.append(light)

            seen.add(tuple(state))

        return len(seen)