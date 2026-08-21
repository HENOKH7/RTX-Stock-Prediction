# -*- coding: utf-8 -*-
"""
Script untuk mengganti semua use_container_width dengan width='stretch'
"""

file_path = 'dashboard_app_advanced.py'

# Read file
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Count before
count_before = content.count('use_container_width=True')
print(f"Found {count_before} occurrences of 'use_container_width=True'")

# Replace all occurrences
content = content.replace('use_container_width=True', "width='stretch'")

# Count after
count_after = content.count("width='stretch'")
print(f"Replaced with {count_after} occurrences of \"width='stretch'\"")

# Write back
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\n✓ Successfully updated {file_path}")
print(f"  Replaced {count_before} instances of deprecated parameter")
