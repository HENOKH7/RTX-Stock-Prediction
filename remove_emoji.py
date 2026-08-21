"""
Script untuk menghilangkan semua emoji dari dashboard_app_advanced.py
Untuk persiapan konsultasi dengan dosen - lebih profesional
"""

import re

# Baca file
with open('dashboard_app_advanced.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Dictionary emoji mapping
emoji_replacements = {
    '🚀': '',
    '⚡': '',
    '📊': '',
    '📈': '',
    '🎯': '',
    '⚠️': '',
    '✅': '',
    '❌': '',
    '💡': '',
    '📉': '',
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
    '⬆️': '[UP]',
    '⬇️': '[DOWN]',
    '📡': '',
    '▲': '[+]',
    '▼': '[-]',
    '→': '[=]',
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
}

# Replace semua emoji
for emoji, replacement in emoji_replacements.items():
    content = content.replace(emoji, replacement)

# Hapus emoji yang tersisa menggunakan regex (untuk emoji yang mungkin terlewat)
# Regex pattern untuk emoji Unicode
emoji_pattern = re.compile(
    "["
    "\U0001F1E0-\U0001F1FF"  # flags (iOS)
    "\U0001F300-\U0001F5FF"  # symbols & pictographs
    "\U0001F600-\U0001F64F"  # emoticons
    "\U0001F680-\U0001F6FF"  # transport & map symbols
    "\U0001F700-\U0001F77F"  # alchemical symbols
    "\U0001F780-\U0001F7FF"  # Geometric Shapes Extended
    "\U0001F800-\U0001F8FF"  # Supplemental Arrows-C
    "\U0001F900-\U0001F9FF"  # Supplemental Symbols and Pictographs
    "\U0001FA00-\U0001FA6F"  # Chess Symbols
    "\U0001FA70-\U0001FAFF"  # Symbols and Pictographs Extended-A
    "\U00002702-\U000027B0"  # Dingbats
    "\U000024C2-\U0001F251" 
    "]+"
)

content = emoji_pattern.sub('', content)

# Bersihkan spasi berlebihan yang mungkin terbentuk
content = re.sub(r' +', ' ', content)  # Multiple spaces to single space
content = re.sub(r'\n\n\n+', '\n\n', content)  # Multiple newlines to double newline

# Tulis ke file baru
with open('dashboard_app_advanced.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("[SUCCESS] Semua emoji telah dihilangkan!")
print("[SUCCESS] File dashboard_app_advanced.py telah diupdate")
print("\nPerubahan yang dilakukan:")
print(f"  - Menghilangkan {len(emoji_replacements)} jenis emoji")
print("  - Membersihkan emoji Unicode lainnya")
print("  - Membersihkan spasi berlebihan")
print("\nFile siap untuk konsultasi dosen!")
