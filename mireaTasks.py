# задание 1
def isValid(s: str) -> bool:
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping.values():  
            stack.append(char)
        elif char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
    
    return len(stack) == 0

print("тесты для задания 1")
print(isValid("()"))       
print(isValid("()[]{}"))   
print(isValid("(]"))       
print(isValid("([)]"))     
print(isValid("{[]}"))     

#Здания 2
def merge(nums1: list, m: int, nums2: list, n: int) -> None:

    i, j, k = m - 1, n - 1, m + n - 1
    
    while i >= 0 and j >= 0:
        if nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1
    
    while j >= 0:
        nums1[k] = nums2[j]
        j -= 1
        k -= 1

print ( " темсты для задания 2")
nums1 = [1,2,3,0,0,0]
merge(nums1, 3, [2,5,6], 3)
print(nums1)

nums2 = [1]
merge(nums2, 1, [], 0)
print(nums2)
# задание 3
def maxProfit(prices: list) -> int:
    min_price = float('inf')
    max_profit = 0
    
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit:
            max_profit = price - min_price
    
    return max_profit

print("тесты для задания 3")
print(maxProfit([7,1,5,3,6,4]))  
print(maxProfit([7,6,4,3,1]))    


# задание 4
def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    char_count = {}
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    for char in t:
        if char not in char_count or char_count[char] == 0:
            return False
        char_count[char] -= 1
    
    return True

print("тесты для задания 4")
print(isAnagram("anagram", "nagaram"))  
print(isAnagram("rat", "car"))          


# задание 5
from collections import deque

class RecentCounter:
    
    def __init__(self):
        self.requests = deque()
    
    def ping(self, t: int) -> int:
        self.requests.append(t)
        
        while self.requests[0] < t - 3000:
            self.requests.popleft()
        
        return len(self.requests)

print ("тесты для задания 5")
recentCounter = RecentCounter()
print(recentCounter.ping(1))     
print(recentCounter.ping(100))   
print(recentCounter.ping(3001))  
print(recentCounter.ping(3002))  


