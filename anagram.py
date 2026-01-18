def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)

# Example
str1 =input("Enter a string:")
str2 =input("Enter a string:")

if is_anagram(str1, str2):
    print("Anagrams")
else:
    print("Not Anagrams")
