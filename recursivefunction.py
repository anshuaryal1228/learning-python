'''
# to show numbers upto n:
def show(n):
    if n==0:
        return              #dont use break as it will break the whole program 
                            #break is used in loops only
    print(n)
    show(n-1)
show(5)
'''