def isPalindrome(s):
    """
    Check if a given string is a palindrome.

    A palindrome is a word, phrase, number, or other sequence of characters that reads the same forward and backward (ignoring spaces, punctuation, and capitalization).

    Args:
        s (str): The input string to check.
    
    Returns:
        bool: True if the string is a palindrome, False otherwise.
    """

    l,r=0,len(s)-1
    while l<r:
        if not s[l].isalnum(): #check if the character l is not alphanumeric
            l+=1
        elif not s[r].isalnum(): #check if the character r is not alphanumeric
            r-=1
        elif s[l].lower()!=s[r].lower(): #check if the lowercase versions of characters l and r are not equal
            return False
        else:
            l+=1
            r-=1
    return True


word='Anavolimilovana'

print(isPalindrome(word))