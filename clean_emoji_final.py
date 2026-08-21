"""
Remove ALL emoji from dashboard - Professional version for dosen consultation
"""

with open('dashboard_app_advanced.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Comprehensive emoji replacement dictionary
replacements = {
    # Arrows and symbols
    '→': '->',
    '▲': '[+]',
    '▼': '[-]',
    '⬆️': '',
    '⬇️': '',
    '➡️': '',
    
    # Common emoji
    '🚀': '',
    '⚡': '',
    '📊': '',
    '📈': '',
    '📉': '',
    '🎯': '',
    '⚠️': '[!]',
    '✅': '[OK]',
    '❌': '[X]',
    '💡': '',
    '🔮': '',
    '💰': '',
    '📅': '',
    '🔍': '',
    '⭐': '',
    '🟢': '[+]',
    '🔴': '[-]',
    '🟡': '[=]',
    '📰': '',
    '🔄': '',
    '🤖': '',
    '🔧': '',
    '🏆': '',
    '📋': '',
    '📡': '',
    '🧭': '',
    '💎': '',
    'ℹ️': '',
    '📁': '',
    '📌': '',
    '✨': '',
    '💯': '',
    '📝': '',
    '🔔': '',
    '🎓': '',
    '⏱️': '',
    '🎨': '',
    '⚙️': '',
    '⏳': '',
    '👆': '',
    '👍': '',
    
    # Mathematical symbols (keep these)
    '²': '2',
    
    # Others
    'ℹ': '',
}

# Apply replacements
for emoji, replacement in replacements.items():
    content = content.replace(emoji, replacement)

# Remove any remaining non-ASCII characters that might be emoji
# But preserve important unicode like degrees, mathematical symbols, etc.
import re

# Remove emoji Unicode ranges while preserving common extended ASCII
def remove_emoji(text):
    emoji_pattern = re.compile("["
        "\U0001F600-\U0001F64F"  # emoticons
        "\U0001F300-\U0001F5FF"  # symbols & pictographs
        "\U0001F680-\U0001F6FF"  # transport & map symbols
        "\U0001F1E0-\U0001F1FF"  # flags (iOS)
        "\U00002702-\U000027B0"  # Dingbats
        "\U000024C2-\U0001F251"
        "]+", flags=re.UNICODE)
    return emoji_pattern.sub(r'', text)

content = remove_emoji(content)

# Write back
with open('dashboard_app_advanced.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("[SUCCESS] All emoji removed from dashboard_app_advanced.py")
print("File is now professional and ready for dosen consultation!")
