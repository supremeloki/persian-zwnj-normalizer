# persian-zwnj-normalizer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Fixes half-spaces (نیم‌فاصله) in Persian text, converts Arabic characters to Persian, and cleans up spacing — the three chores every Persian NLP pipeline needs first.

## 🚀 Overview

Persian text from the wild is messy: «میخواهم» instead of «می‌خواهم», Arabic «ي/ك» hiding inside Persian words, ASCII digits mixed with Persian ones, and punctuation glued to words. This library fixes all of it in one pass, with a rule-based engine (prefix/suffix ZWNJ rules), LRU-cached word processing for speed, and zero external dependencies.

## ✨ Features

- **Half-space correction:** `می`/`نمی` prefixes and `ها/های/ترین/تر` suffixes get proper ZWNJ
- **Character normalization:** Arabic ي→ی، ك→ک، ة→ه and more
- **Digit conversion:** ASCII and Arabic-Indic digits → Persian ۰-۹
- **Spacing cleanup:** collapses multi-spaces, fixes `,;?` to Persian forms, removes space-before-punctuation
- **Diacritic removal:** strips تشدید/fatha/kasra noise for search pipelines
- **LRU word cache:** repeated words normalize in O(1)
- **Zero dependencies:** pure standard library

## 🚧 Structure

```
persian-zwnj-normalizer/
├── src/zwnj_normalizer/
│   ├── __init__.py
│   └── core.py
├── tests/
│   └── test_core.py
├── README.md
└── pyproject.toml
```

## 📦 Installation

### For Development

```bash
git clone https://github.com/supremeloki/persian-zwnj-normalizer.git
cd persian-zwnj-normalizer
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

## 📋 Requirements

- Python 3.11+
- No runtime dependencies

## 🏃 Quick Start

```python
from zwnj_normalizer import normalize_all

text = "من  كتابها را  ميخوانم ,او نميرود ؟"
clean = normalize_all(text)
print(clean)
```

### Individual operations

```python
from zwnj_normalizer import fix_half_spaces, normalize_characters, remove_diacritics

fix_half_spaces("میروم")
normalize_characters("كتاب 2024")
remove_diacritics("مُحَمَّد")
```

## 🔧 Error Handling

All operations are total functions on `str` — malformed input never raises; it passes through unchanged where no rule applies.

## 🧪 Testing

```bash
pytest tests/ -v
```

## 📝 Code Quality

- Full type hints (`X | None` style)
- Zero comments — names carry the meaning
- `ruff` clean

## 📄 License

MIT — see [LICENSE](LICENSE).

## 👤 Author

**Kooroush Masoumi**

---

⭐ Star this repo if you find it useful!
