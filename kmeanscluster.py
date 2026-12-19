# import pandas as pd
# from sklearn.cluster import KMeans
# from sklea

s = input("Enter a string: ")
rev = ""

for i in s:
    rev = i + rev

if s == rev:
    print("Palindrome")
else:
    print("Not a Palindrome")