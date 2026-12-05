class Solution:
    def reverse(self, x: int) -> int:
        # Handle the edge case where abs(-2**31) would exceed 32-bit signed max
        if x == -2147483648:
            return 0

        sign = -1 if x < 0 else 1
        x = abs(x)
        res = 0

        # Max 32-bit signed integer is 2,147,483,647
        INT_MAX = 2147483647
        limit = INT_MAX // 10  # 214748364

        while x != 0:
            digit = x % 10
            x //= 10

            # Check if multiplying by 10 will overflow
            if res > limit:
                return 0
            # Check if adding the last digit will exceed 2147483647 (or 2147483648 for negative)
            if res == limit and (
                (sign == 1 and digit > 7) or (sign == -1 and digit > 8)
            ):
                return 0

            res = res * 10 + digit

        return res * sign

  