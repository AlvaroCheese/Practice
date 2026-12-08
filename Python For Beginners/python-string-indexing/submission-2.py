def print_first_char(word: str) -> None:
    print(word[0])

def print_second_char(word: str) -> None:
    print(word[1])

def print_last_char(word: str) -> None:
# Both are correct but one use less writing.
#    length = len(word) 
#    length = length - 1
#    print(word[length])
    
    length = len(word) - 1
    print(word[length])

# do not modify below this line
print_first_char("hello")
print_second_char("hello")
print_last_char("hello")

print_first_char("yay")
print_second_char("yay")
print_last_char("yay")
