# Q.1:  Find the intersection of two list
# a = [1,2,3,4,5,6]
# b = [4,5,6,7,8,9]
# def intersection(lst1, lst2):
#     common_list = []
#     for i in lst1 :
#         if i in lst2 and i not in common_list :
#             common_list.append(i)
#     return common_list
# print(intersection(a,b))

# # or

# def intersection1(lst1, lst2):
#     return [i for i in lst1 if i in lst2]
# print(intersection1(a,b))
#---------------------------------------------------------

# Q.2: Find the most frequent elements in a list 

# a = [1,2,3,3,3,4,4,5,5,5,5]
# def most_freq(lst):
#     max_count = 0
#     most_freq = None
#     for i in lst :
#         count = lst.count(i)
#         if count > max_count:
#             max_count = count
#             most_freq = i 
#     return most_freq, max_count

# c , d = most_freq(a)  # most_freq() function return us two value "most_freq" and "max_count" and we store those in c, d

# print(f"The most frequent element is : {c} and it is {d} times " )
    
#-------------------------------------------------------

# Q.3: Cumulative sum of a list 
# a = [1,2,3,4,5]
# def cumulative(list):
#     cum_sum = []
#     total = 0 
#     for i in list: 
#         total = total + i 
#         cum_sum.append(total)
#     return cum_sum 
# print(cumulative(a))

#-------------------------------------------
# Q.4: Remove the duplicate of a list
# a = [1,2,2,3,3,4,4,4,5]
# def remove_duplicate(list):
#     unique = []
#     for i in list:
#         if i not in unique:
#             unique.append(i)
#     return unique
# print(remove_duplicate(a))
# # or 
# print(list(set(a)))
#------------------------------------------

# Q.5: Find the index of an elements in tuple 
# a = (1,10,110,100,210)

# def find_index(i,j):               # i = tuple , j = elements 
#     return i.index(j) if j in i else "Not in tuple" 

# print(find_index(a, 110))
#---------------------------------------------------

# Q.6:  Find the most frequent value in dictionary

# a = {'a':1,'b':2, 'c':3, 'd':3, 'e':2, 'f':3}

# def most_freq(dct):
#     frequency = {}
#     for i in dct.values():
#         if i not in frequency : 
#             frequency [i] = 0 
#         frequency[i] += 1
#     max_value = max(frequency, key = frequency.get)
#     return max_value

# print(most_freq(a))
#--------------------------------------

# Q.7: Marge two dictionary with summation
# a = {'a':10,'b':20, 'c':30, 'd':35, 'e':25, 'f':40}
# b = {'a':15,'b':25, 'c':35, 'd':35, 'e':25, 'f':40}

# def merge_dict (a,b):
#     result = a.copy()
#     for key, value in b.items():
#         if key in result :
#             result[key] += value
#         else:
#             result[key] = value
#     return result
# print(merge_dict(a,b))
#------------------------------------------

# Q.8: Flatten a nested dictionary
# kisui bujhi nai

#----------------------------------

# Q.9: Sort a dictionary by values 
# a = {'a':50,'b':60, 'c':30, 'd':35, 'e':25, 'f':40}

# def sort_by_value(a):
#     sorted_item = sorted(a.items(), key = lambda item: item[1]) 

#     return {key: value for key, value in sorted_item}
# print(sort_by_value(a))



    
