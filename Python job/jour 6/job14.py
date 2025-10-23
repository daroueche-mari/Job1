def my_long_word(n, s): 
    return [word for word in s.split() if len(word) > n]

print(my_long_word(5, "particulierment"))


