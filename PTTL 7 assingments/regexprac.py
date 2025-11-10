import re

text_content = """
My favorite programming language is Python.
python is versatile and easy to learn.
This script will replace all instances of 'python' (case-insensitive)
with a new word. What a great test for Python!
"""

print(text_content)

pattern_to_find = r"[aeiou]"
pattern_to_replace = " "

new_text = re.sub(pattern_to_find,pattern_to_replace,text_content,flags=re.IGNORECASE)
print(new_text)