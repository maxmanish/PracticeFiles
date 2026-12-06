#Write a program to remove duplicate elements from a list.
# L1 = [1,2,3,4,6,56,78,34,56,4,3,1,3,6,8,9,4,3,2,7]
# L2=[]
# for val in L1:
#     if val in L2:
#         pass
#     else:
#         L2.append(val)
# print(L2)

# L=[1,2,3,4,5,6,7,8,7,6,5,4,45,78,31,30,45,56,5,6,7,8,9,0]
# L1=[]
# for i in L:
#     if i not in L1:
#         L1.append(i)
# print(L1)

# # x=input("Enter an String to find number of vowels: ")
# x=input("Enter an String to find number of vowels: ")
# count=0
# for i in x:
#     if i in ('a','e','i','o','u'):
#         count+=1
# print("number of vowel is:",count)

#Remove duplicates from a list without using another list
# L=[1,2,3,4,5,5,5,6,7,8,7,6,5,4,45,78,31,30,45,56,5,6,7,8,9,0]
# i=0
# while (i<len(L)):
#     j=i+1
#     while (j<len(L)):
#         if (L[i]==L[j]):
#             L.pop(j)
#         else:
#             j+=1
#     i+=1
# print(L)

#Count how many times each word appears in a sentence
#s = "Mr Kumar of number of Kumar Mr Kumar number welcome"
# ls=s.split()
# print(ls)
# word={}
# for i in ls:
#     if i in word:
#         word[i] += 1
#     else:
#         word[i] = 1
# print(word)

# Merge Two Lists into a Dictionary
# key = ["a","b","c","d","e"]
# val = [1,2,3]
# i=0
# resultdict = {}
# while i<len(key):
#     if i<len(val) and val[i] is not None:
#         resultdict[key[i]] = val[i]
#     else:
#         resultdict[key[i]] = "Empty"
#     i+=1
# print(resultdict)

# print("Create a dictionary that stores numbers from 1 to 5 as keys and their squares as values")
# mydict={}
# for i in range(5):
#     mydict[i+1] = (i+1)**2
# print(mydict)

# # print("Take a sentence as input and create a dictionary that stores each word and its length")
# s = input("Enter the sentence")
# l=s.split()
# print(l)
# mydict={}
# for val in l:
#     mydict[val] = len(val)
# print(mydict)

# odd even dictionary
# l = [1,4,5,6,7,8,9,6,54,3,4,67,8,89,67,5,4,56]
# mydict = {}
# for val in l:
#     if val%2==0:
#         mydict[val]="Even"
#     else:
#         mydict[val]="Odd"
# print(mydict)

# # Create a dictionary from a list
# l = [1,4,5,6,7,8,9,6,54,3,4,67,8,89,67,5,4,56]
# mydict1 = {}
# for val in l:
#     mydict1[val]="Yes"
# print(mydict1)

# Count the frequency of each character in a string (ignore spaces)
# s = "TheGameofnumbers"
# dc = {}
# i=0
# for val in s:
#     if val == s[i]:
#         dc[val]+=1
#     i+=1
# print(dc)

# Create a dictionary of items and prices
# items = ["pen", "book", "eraser"]
# prices = [10, 50, 5]
# dc1={}
# i=0
# for item in items:
#     dc1[item] = prices[i]
#     i+=1
# print(dc1)

# # create a dictionary where key = word, value = number of vowels in that word
# items = ["pen", "book", "eraser","monkey","cloud"]
# dc1={}
# i=0
# for item in items:
#     vc=0
#     for ch in item:
#         if ch in ("a","e","i","o","u"):
#             vc+=1
#     dc1[item]=vc
# print(dc1)

# Given a dictionary, swap keys and values
# dc2={'pen': 'red', 'book': 'nice', 'eraser': 'clean', 'monkey': 'huge', 'cloud': 'rainy'}
# dc3={}
# for key, value in dc2.items():
#     dc3[value]=key
# print(dc3)

#Given a list of integers, find all pairs whose sum is equal to a given number
# l = [1,4,5,6,7,8,9,6]
# num=10
# i=0
# j=0
# for val in l:
#     for j in range(i,len(l)):
#         if val + l[j] == 10:
#             print(val,"and",l[j], "are pairs of 10")
#     i+=1

#Question: Given a sentence, find the first non‑repeating character
# s = "hdhliunThdheGahdmeosdhfdgfnumbers"
# nrc="nrc not found"
# for i in range(len(s)):
#     for j in range(i+1,len(s)): #s[i+1:]:
#         if s[i] != s[j]:
#             nrc="nrc found"
#             break
# if nrc=="nrc found":
#     print("non repeating char found is:", s[i])

# s = "hdhliunThdheGahdmeosdhfdgfnumbers"
# nrc = "nrc not found"

# s = "hdhiunThdheGahdmeosdhfdgfnumbers"
# nrc = "nrc not found"
# for i in range(len(s)):
#     is_repeating = False
#     for j in range(len(s)):
#         if i != j and s[i] == s[j]:
#             is_repeating = True
#             break  # Found a duplicate, no need to check further
            
#     if not is_repeating:
#         nrc = s[i]
#         break  # Found the first non-repeating character, stop outer loop

# if nrc != "nrc not found":
#     print("Non-repeating char found is:", nrc)
# else:
#     print("not found")

#Remove consecutive duplicate characters from a string (without using another list)
# s="aaaabbccddcccca"
# l=list(s)
# i=0
# while (i < (len(l)-1)):
#     if l[i]==l[i+1]:
#         l.pop(i+1)
#     else:
#         i+=1
# print(l)

#Remove consecutive duplicate characters from a string (using another list)
# s="aaaabbccddcccca"
# l=list(s)
# i=0
# l1=[l[i]]
# while (i<len(l)-1):
#     if(l[i]!=l[i+1]):
#         l1.append(l[i+1])
#     i+=1
# print(l1)

#Check if a string is a palindrome with and without using a loop
# s = "xabcdedcbaxy"
# i=1
# paliandrome=False
# for char in s:
#     if char != s[len(s)-i]:
#         paliandrome=False
#         break
#     else:
#         paliandrome=True
#     i+=1
# print("paliandrome: ",paliandrome)

#Count the number of each vowel in a string without using a loop
# s="madaemen2kemdkemnfhkwomucruiasmw"
# dict4={'a':0,'e':0,'i':0,'o':0,'u':0}
# for char in s:
#     if char in "aeiou":
#         dict4[char] = dict4.get(char) + 1
#     # if char =="a": dict4["a"]+=1
#     # if char =='e': dict4['e']+=1
#     # if char =='i': dict4['i']+=1
#     # if char =='o': dict4['o']+=1
#     # if char =='u': dict4['u']+=1
# print(dict4)

#Remove all spaces from a string without using loops
# s="Manish Kumar Barnwal"
# l=s.split()
# s1="".join(l)
# print(s1)

#Given a list, find the maximum and minimum values with/without using loops
# l = [1,4,5,6,71,8,9,6]
# max=0
# for i in range(1,len(l)):
#     if l[i] > max:
#         max = l[i]
#     i+=1
# print(max)

#Given a list of numbers, return a new list containing only even numbers (no loops)
# l = [1,4,5,6,71,8,9,6]
# result = list(filter(lambda x: x%2==0, l))
# print(result)

# #Keep numbers greater than 10
# l = [1,4,5,6,71,8,9,6,34]
# gt10 = list(filter(lambda x: x>10, l))
# print(gt10)

#Convert all numbers to squares (using map)
# l = [1,4,5,6,71,8,9,6,34]
# l1= list(map (lambda x: x*x, l) )
# print(l1)

#From a list, square only even numbers
# l = [1,4,5,6,71,8,9,6,34]
# l1 = list(map( lambda x: x**2 if x%2==0 else x,l))
# print(l1)

#Given a number n, determine whether it is a Harshad number (number divisible by the sum of its digits)
