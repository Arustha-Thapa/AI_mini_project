import os

for root, _, files in os.walk('.'):
    for f in files:
        if f.endswith('.py'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as file:
                content = file.read()
            # Replace escaped quotes
            new_content = content.replace('\\"', '"')
            if content != new_content:
                with open(path, 'w', encoding='utf-8') as file:
                    file.write(new_content)
