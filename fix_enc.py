import os
def fix_file(path):
    print(f'Fixing {path}...')
    try:
        with open(path, 'r', encoding='utf-8') as f:
            c = f.read()
        replacements = [
            ('ðŸŒ¿', '🌿'),
            ('ðŸ... Navigation', '🧭 Navigation'),
            ('ðŸ   Home', '🏠 Home'),
            ('ðŸ   Home', '🏠 Home'),
            ('ðŸ’¬ Chat with Papers', '💬 Chat with Papers'),
            ('ðŸ’¬ Interactive Chat', '💬 Interactive Chat'),
            ('ðŸ’¬ Chat', '💬 Chat'),
            ('ðŸ’¬', '💬'),
            ('ðŸ“„ Paper Browser', '📄 Paper Browser'),
            ('ðŸ“„ Papers', '📄 Papers'),
            ('ðŸ“„', '📄'),
            ('ðŸ“Š Analytics', '📊 Analytics'),
            ('ðŸ“Š', '📊'),
            ('ðŸ“š', '📚'),
            ('ðŸ”¢', '🔢'),
            ('ðŸ“…', '📅'),
            ('ðŸ¤–', '🤖'),
            ('ðŸŽ¯', '🎯'),
            ('ðŸ“‹', '📋'),
            ('ðŸ” ', '🔍'),
            ('ðŸ”', '🔍'),
            ('ðŸ“', '📄'),
            ('ðŸ‘€', '👀'),
            ('ðŸ”Ž', '🔎'),
            ('Â·', '·'),
            ('â€”', '—'),
            ('â€“', '–'),
            ('â€œ', '\"'),
            ('â€\u009d', '\"'),
            ('ðŸ—‘ï¸ ', '🗑️'),
            ('ðŸ“Ž', '📎'),
            ('ðŸ§ ', '🧠'),
            ('ðŸ“Œ', '📌'),
            ('ðŸ—º', '🧭'),
            ('ðŸ“¦', '📦'),
            ('ðŸ  ', '🏠'),
            ('ðŸŒ ', '��')
        ]
        for old, new in replacements:
            c = c.replace(old, new)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(c)
        print('Success.')
    except Exception as e:
        print(f'Failed: {e}')

for f in ['app/main.py', 'app/pages/1_Chat.py', 'app/pages/2_Papers.py', 'app/pages/3_Analytics.py']:
    if os.path.exists(f):
        fix_file(f)