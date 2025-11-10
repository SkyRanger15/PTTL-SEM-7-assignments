import re
import os

with open('Find and replace\sample.txt', 'r') as file:
    content = file.read()


new_content = re.sub(r'text', 'content', content, flags=re.IGNORECASE)

with open('output.txt', 'w') as file:
    file.write(new_content)

print("Operation complete. Check 'output.txt'.")