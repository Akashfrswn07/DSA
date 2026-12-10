# Last updated: 10/12/2026, 8:43:47 pm
class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        ans=[""]*n
        for i in range(1,n+1):
            if i % 3==0 and i % 5==0:
                ans[i-1]="FizzBuzz"
            elif i%3==0:
                ans[i-1]="Fizz"
            elif i%5==0:
                ans[i-1]="Buzz"
            else:
                ans[i-1]=str(i)
        return ans