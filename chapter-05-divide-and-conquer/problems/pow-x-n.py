"""
50. Pow(x, n)
LeetCode: https://leetcode.com/problems/powx-n/
"""




class Solution:
    def myPow(self, x: float, n: int) -> float:
        """
        Calculate x^n using divide and conquer approach.

        Time Complexity: O(log n)
        Space Complexity: O(log n) due to recursion stack
        """
        # Handle negative exponent
        if n < 0:
            x = 1 / x
            n = -n

        return self._pow_helper(x, n)

    def _pow_helper(self, x: float, n: int) -> float:
        """Helper function for recursive power calculation."""
        # Base case
        if n == 0:
            return 1.0

        # Divide and conquer
        half = self._pow_helper(x, n // 2)

        # If n is even: x^n = (x^(n/2))^2
        if n % 2 == 0:
            return half * half
        # If n is odd: x^n = x * (x^(n/2))^2
        else:
            return x * half * half


class SolutionIterative:
    def myPow(self, x: float, n: int) -> float:
        """
        Iterative approach using binary exponentiation.

        Time Complexity: O(log n)
        Space Complexity: O(1)
        """
        # Handle negative exponent
        if n < 0:
            x = 1 / x
            n = -n

        result = 1.0
        current_product = x

        while n > 0:
            # If current bit is 1, multiply result by current_product
            if n % 2 == 1:
                result *= current_product

            # Square the current product for next bit
            current_product *= current_product

            # Move to next bit
            n //= 2

        return result


# Test cases
if __name__ == "__main__":
    sol = Solution()
    sol_iter = SolutionIterative()

    # Test case 1
    assert abs(sol.myPow(2.0, 10) - 1024.0) < 1e-5
    assert abs(sol_iter.myPow(2.0, 10) - 1024.0) < 1e-5

    # Test case 2
    assert abs(sol.myPow(2.1, 3) - 9.261) < 1e-3
    assert abs(sol_iter.myPow(2.1, 3) - 9.261) < 1e-3

    # Test case 3
    assert abs(sol.myPow(2.0, -2) - 0.25) < 1e-5
    assert abs(sol_iter.myPow(2.0, -2) - 0.25) < 1e-5

    # Edge cases
    assert abs(sol.myPow(1.0, 1000000) - 1.0) < 1e-5
    assert abs(sol.myPow(2.0, 0) - 1.0) < 1e-5

    print("All test cases passed!")