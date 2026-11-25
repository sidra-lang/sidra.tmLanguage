# geisha.tmLanguage

TextMate syntax highlighting grammar (`source.geisha`) and editor language configuration for the **Geisha** programming language (`.gsa`), compatible with **GitHub Linguist**, **VS Code**, **TextMate 2**, **Sublime Text**, and **Shiki / Starry Night**.

## Highlights

- **Canonical extension & scope**: `.gsa` (`scopeName`: `source.geisha`)
- **PCRE + Oniguruma portable**: Every pattern uses fixed-width lookbehinds and portable regex syntax so it compiles cleanly under both GitHub Linguist's PCRE grammar compiler and VS Code / TextMate's Oniguruma engine.
- **Full Geisha language coverage**:
  - Module system (`mod`, `pub mod`, `use`, `pub use`, `open`, `as`)
  - Algebraic data types (`data`), type aliases (`type`), open `concept` & `instance` declarations, `forall ... =>` schemes
  - Symbolic operator definitions (`def (<+>)(...)`), forward signatures (`(<+>): ...`), and first-class operator sections (`(+)`, `(~)`, `(|>)`)
  - Scala/Swift-style custom symbolic operators (`|>`, `::`, `<+>`, `+:`, etc.), bitwise shifts (`<<`, `>>`, `>>>`), and postfix `Result` `?` error propagation
  - C `extern "..." def` FFI declarations, built-in types (`Int`, `Int64`, `Float`, `String`, `Cell`, `MutArray`, `Task`, `Chan`, `MVar`, `Actor`, ...), `Send` concurrency marker, and runtime intrinsics
  - Strings, character literals, escape validation, floats/integers, and `//` & `/* ... */` comments

## Repository Layout

| Path | Description |
| --- | --- |
| `syntaxes/geisha.tmLanguage.json` | Canonical TextMate grammar (`source.geisha`) |
| `language-configuration.json` | Bracket matching, auto-closing pairs, comment toggling, and indentation rules |
| `package.json` | Ready-to-install VS Code / VSCodium / Cursor / Antigravity extension manifest |
| `samples/showcase.gsa` | Runnable, representative Geisha sample module (suitable for Linguist `samples/Geisha/`) |
| `tests/validate_grammar.py` | Schema, `#repository` link, and PCRE/Oniguruma regex portability validator |

## Local Usage (VS Code / Cursor / Antigravity)

Symlink or copy this repository into your editor's extensions directory:

```sh
ln -s "$(pwd)" ~/.vscode/extensions/geisha-lang.geisha-tmlanguage-0.1.0
```

Reload the window and open any `.gsa` file.

## GitHub Linguist Integration Reference

When submitting Geisha to [`github-linguist/linguist`](https://github.com/github-linguist/linguist):

1. Add the `languages.yml` entry:
   ```yaml
   Geisha:
     type: programming
     color: "#d94f70"
     extensions:
     - ".gsa"
     tm_scope: source.geisha
     ace_mode: text
   ```
2. Register this grammar repository:
   ```sh
   script/add-grammar https://github.com/geisha-lang/geisha.tmLanguage
   ```
3. Copy `samples/showcase.gsa` (and a module from [`geisha-lang/geisha.gsa`](https://github.com/geisha-lang/geisha.gsa)) into `samples/Geisha/`.

## Validation

```sh
python3 tests/validate_grammar.py
```

## License

[MIT](LICENSE)
