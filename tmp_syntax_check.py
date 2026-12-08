import ast
from pathlib import Path
p = Path(r'd:/project IBM/grocery/management/commands/load_recipe_data.py')
text = p.read_text(encoding='utf-8')
try:
    ast.parse(text, filename=str(p))
    print('AST OK')
except SyntaxError as e:
    print('SyntaxError:', e.msg)
    print('line', e.lineno, 'offset', e.offset)
    lines = text.splitlines()
    start = max(1, e.lineno - 6)
    end = min(len(lines), e.lineno + 6)
    for i in range(start, end + 1):
        print(f'{i}: {lines[i-1]}')
