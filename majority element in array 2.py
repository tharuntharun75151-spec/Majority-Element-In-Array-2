def majorityelement(nums):
    n=len(nums)
    d={}
    out=[]
    for i in range(len(nums)):
        if nums[i] in d:
 
            d[nums[i]]+=1
        else:
            d[nums[i]]=1
    for key,values in d.items():
        if values>n//3:
            out.append(key)
    return out
nums=list(map(int,input().split()))  
print(majorityelement(nums))