"""
https://leetcode.com/problems/valid-parenthesis-string/description/

Given a string s containing only three types of characters: '(', ')' and '*', return true if s is valid.

The following rules define a valid string:

Any left parenthesis '(' must have a corresponding right parenthesis ')'.
Any right parenthesis ')' must have a corresponding left parenthesis '('.
Left parenthesis '(' must go before the corresponding right parenthesis ')'.
'*' could be treated as a single right parenthesis ')' or a single left parenthesis '(' or an empty string "".
 

Example 1:

Input: s = "()"
Output: true
Example 2:

Input: s = "(*)"
Output: true
Example 3:

Input: s = "(*))"
Output: true
Example 4:

Input: s = "("
Output: false

Note: as * gives us differnt way to select ( or ) or - this can be solved using backtracking ( greedy) algo
but optimal solution is to track count of (, see the comment below.

"""


class Solution:
    def checkValidString(self, s: str) -> bool:
        # track how many opening parenthesis are there 
        high, low = 0,0
        for c in s:
            # opening parenthesis will always increase count
            if c == "(":
                high+=1
                low+=1
            # closing parenthesis will always decrease count    
            elif c == ")":
                high-=1
                low-=1
            # * parenthesis will always count +1, -1, 0    
            else:
                low-=1
                high+=1
            # if hight is -ve that means there is no opening parantesis to balance closing paranthesis, so expression is invalid
            if high < 0:
                return False
            # Tricky for using *
            #ex: ()* -> at * low = 0 , high = 0 then at * -" (, - ,)" -> (+1, 0 ,-1) , so for ( -> low=1, high = 1 )
                                                                                        #  for ) -> low = -1 , high = -1
                                                                                        #  for - -> low=0, high = 0
            # ** ->        for  -> low = -1, high = 1 ie (,),- -> (+1, -1, 0) but taking ) is invalid so either i can take ( or blank 
            # so for low i will always need value >0  
            low = max(low,0)
        return low == 0
        
