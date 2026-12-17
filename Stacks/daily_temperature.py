#problem no 739 - Daily Temperatures

#optimized approach using stack
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        result = [0]*len(temperatures)
        for i in range(len(temperatures)):
            if not stack or stack[-1][1] > temperatures[i]:
                stack.append((i,temperatures[i]))
            else:
                while stack and temperatures[i] > stack[-1][1]:
                    popped = stack.pop()
                    result[popped[0]] = (i-popped[0])
                stack.append((i,temperatures[i]))
                

        return result
        

#Brute Force Approach
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        result = []
        for i in range(len(temperatures)):
            found = False
            for j in range(i+1,len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    result.append(j-i)
                    found = True
                    break

            if found == False:
                result.append(0)

        return result

        