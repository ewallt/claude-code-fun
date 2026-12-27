"""Copy the text of artifacts/better-than-that/ into the Better Than That tab
on artifacts/index.html and artifacts/mark/index.html.
Edit the better-than-that page, then run:  python3 inline_better.py <gh-pages checkout>
"""
import re, sys, os
root = os.path.join(sys.argv[1], 'artifacts')
src = open(os.path.join(root, 'better-than-that/index.html')).read()
css = src[src.index('<style>') + 7:src.index('</style>')]
body = src[src.index('<h2 '):src.rindex('</div>\n</body>')]
# The tab's introduction already states the idea, so skip the one-line quote here.
body = re.sub(r'<blockquote class="big">.*?</blockquote>\n', '', body)
rules = []
for sel, decl in re.findall(r'^\s*([^{}\n]+)\{([^{}]*)\}', css, re.M):
    if sel in ('body', '.wrap', 'h1', '.sub', 'blockquote.big'):
        continue
    if sel == 'h2':
        decl += ';letter-spacing:normal;text-transform:none;font-family:inherit'
    rules.append('  ' + ','.join('.study ' + s.strip() for s in sel.split(',')) + '{' + decl + '}')
rules.append('  .study{font-size:18px;line-height:1.6}')
rules.append('  .study .sub{margin:0 0 20px}')
style = '  /* study:start */\n' + '\n'.join(rules) + '\n  /* study:end */\n'
block = ('<!-- study:start -->\n  <div class="study">\n<p class="sub">Adventist Foundation: written for Seventh-day Adventists.</p>\n'
         + body + '  </div>\n<!-- study:end -->\n')
for f in ('index.html', 'mark/index.html'):
    p = os.path.join(root, f)
    s = open(p).read()
    s = re.sub(r'  /\* study:start \*/.*?/\* study:end \*/\n', '', s, flags=re.S)
    s = s.replace('</style>', style + '</style>', 1)
    pat = r'<!-- study:start -->.*?<!-- study:end -->\n|  <a class="card" href="[^"]*better-than-that/">.*?</a>\n'
    s, n = re.subn(pat, lambda m: block, s, flags=re.S)
    assert n == 1, (f, n)
    open(p, 'w').write(s)
    print('updated', f)
