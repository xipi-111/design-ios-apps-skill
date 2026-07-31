# Contributing

Contributions are welcome.

## Before opening a pull request

Run:

```bash
python3 scripts/validate_style_catalog.py
python3 scripts/validate_color_recipes.py
python3 -m py_compile scripts/*.py
```

When adding or changing a style:

1. explain the product mechanism it improves;
2. keep it visibly distinct from its nearest atlas neighbor;
3. update both the human-readable atlas and machine-readable catalog;
4. define a color contract whose area budget sums to 100%;
5. validate a real rendered artifact and preserve failed attempts;
6. avoid copying a specific designer's composition, branding, text, or signature assets.

Please keep pull requests focused and include the validation evidence used.
