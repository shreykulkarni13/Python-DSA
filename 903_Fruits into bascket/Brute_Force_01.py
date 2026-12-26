fruits = [3,3,3,1,2,1,1,2,3,3,4]

def totalFruit(fruits):
    ...
    l = 0
    total = 0
    result = 0
    map = {}
    
    for r in range (0,len(fruits)):
        if fruits[r] in map:
            map[fruits[r]] += 1
        
        else:
            map[fruits[r]] = 1
        total += 1
            
        
        while len(map) > 2:
            map[fruits[l]] -= 1
            total -= 1

            if map[fruits[l]] == 0:
                map.pop(fruits[l])
            l += 1
        result = max(total,result)

    
    return result
        
            

print (totalFruit(fruits))