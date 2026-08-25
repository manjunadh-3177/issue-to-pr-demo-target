def reverse_words(sentence):
    return ' '.join(reversed(sentence.split()))
def is_palindrome(s):
    return s == s[::-1]