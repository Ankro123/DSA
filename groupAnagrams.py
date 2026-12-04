strs = ['act', 'cat', 'bat', 'tab', 'tac', 'sat']


def groupAnagrams(strs):
    
    temp = []
    for str in strs:
        temp.append(''.join(sorted(str)))
    

    grouped_indices = {}
    grouped = []
    for i, str in enumerate(temp):
        if str not in grouped_indices:
            grouped_indices[str] = []
        
        grouped_indices[str].append(i)
         
    
    grouped = [
    [strs[index] for index in v]
    for v in grouped_indices.values()
]
    print(grouped)    
    
groupAnagrams(strs=strs)