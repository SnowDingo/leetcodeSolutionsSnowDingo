class Solution:
    def isPalindromic(self, s: str) -> bool:
        # this question is basically asking first convert these str to char each then binary and forge a binary string then check for palindrome
        binarystring = ""
        charized = list(s)
        for i in range(0,len(charized)):
            binarystring = binarystring + format(ord(charized[i]),'08b')
        # check for palindromes
        print(binarystring)
        for i in range(0,len(binarystring)//2):
            if(binarystring[i] == binarystring[(-i-1)]):
                continue
            else:
                return False
        return True