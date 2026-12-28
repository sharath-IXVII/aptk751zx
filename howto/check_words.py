"""Every translation has every line, every event word, in the English order.  python howto/check_words.py train"""
import importlib, re, sys
from pathlib import Path
H = Path(__file__).parent; sys.path.insert(0, str(H)); k = sys.argv[1]; st = importlib.import_module("story_" + k); src = (H / f"{st.MODEL}.py").read_text() + (H / f"story_{k}.py").read_text(); bad = 0
need = {}
for i, w in re.findall(r'\bw\("(\w+)", "(\w+)"', src): need.setdefault(i, set()).add(w)
for lang, d in importlib.import_module("words_" + k).WORDS.items():
    for i, text, _ in st.LINES:
        en = [w.strip(".,?!").lower() for w in text.split()]; tags = re.findall(r"\|(\w+)", d.get(i, "")); miss = need.get(i, set()) - set(tags); pos = []
        for t in tags: pos += [n for n, w in enumerate(en) if w == t and n > (pos[-1] if pos else -1)][:1]
        if re.search(r"\|\w+[^\s\w]", d.get(i, "")): bad += 1; print(lang, i, "the comma or stop must stand before the |tag")
        if i not in d or miss or len(pos) != len(tags): bad += 1; print(lang, i, "missing", miss, "order", tags)
print("all translations fit" if not bad else f"{bad} problems"); sys.exit(bool(bad))
