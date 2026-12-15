"""Assemble index.html from src/ (head.html + body.html + core.js + app.js) and write scripts/core.cjs for Node.
Run from anywhere: python3 tools/assemble.py"""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
core, app = rd('src/core.js'), rd('src/app.js')
html = rd('src/head.html') + rd('src/body.html') + '<script>\n{\n' + core + '\n' + app + '\n}\n</script>\n</body></html>\n'
open(os.path.join(R, 'index.html'), 'w', encoding='utf-8').write(html)
open(os.path.join(R, 'scripts/core.cjs'), 'w', encoding='utf-8').write('/* Generated from src/core.js: shared with index.html */\n' + core + '\nmodule.exports={nonSport,compileQ,classifyWith,recFrom,parsePubmedXml};\n')
print('index.html', len(html) // 1024, 'KB')
