class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        num1 = num1[::-1]
        num2 = num2[::-1]

        resAsInt = 0
        for i in range(len(num1)):
            carryOver = 0
            singleRes = 0
            multiplier = int(num1[i])

            for j in range(len(num2)):
                res = (int(num2[j]) * multiplier) + carryOver

                carryOver = res // 10
                singleRes += (res % 10) * (10 ** j)
            
            if carryOver != 0:
                singleRes += carryOver * (10 ** len(num2))

            resAsInt += singleRes * (10 ** i)
        
        return str(resAsInt)
