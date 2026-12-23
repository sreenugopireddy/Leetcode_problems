
class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        a = []
        i = 1

        while i <= n:
            if i % 3 == 0 and i % 5 == 0:
                a.append("FizzBuzz")
            elif i % 3 == 0:
                a.append("Fizz")
            elif i % 5 == 0:
                a.append("Buzz")
            else:
                a.append(str(i))

            i += 1

        return a
