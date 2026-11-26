class Solution:
    def canAliceWin(self, n: int) -> bool:
        first_removal = 10 
        flag = True

        if n < 10:
            return False
            
        else:
            for i in range(10):
                if flag:
                    if n >= first_removal:
                        n -= first_removal
                        first_removal -= 1
                        flag = not flag 
                    else:
                        return False
                else:
                    if n >= first_removal:
                        n -= first_removal
                        first_removal -= 1
                        flag = not flag 
                    else:
                        return True


        if flag:
            return False
        else:
            return True

                