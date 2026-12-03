# sidra.tmLanguage

TextMate syntax highlighting grammar (`source.sidra`) and editor language configuration for the **Sidra** programming language (`.sdr`), compatible with **GitHub Linguist**, **VS Code**, **TextMate 2**, **Sublime Text**, and **Shiki / Starry Night**.

## Highlights

- **Canonical extension & scope**: `.sdr` (`scopeName`: `source.sidra`)
- **PCRE + Oniguruma portable**: Every pattern uses fixed-width lookbehinds and portable regex syntax so it compiles cleanly under both GitHub Linguist's PCRE grammar compiler and VS Code / TextMate's Oniguruma engine.
- **Full Sidra language coverage**:
  - Module system (`mod`, `pub mod`, `use`, `pub use`, `open`, `as`)
  - Algebraic data types (`data`), type aliases (`type`), open `concept` & `instance` declarations, `forall ... =>` schemes
  - Symbolic operator definitions (`def (<+>)(...)`), forward signatures (`(<+>): ...`), and first-class operator sections (`(+)`, `(~)`, `(|>)`)
  - Scala/Swift-style custom symbolic operators (`|>`, `::`, `<+>`, `+:`, etc.), bitwise shifts (`<<`, `>>`, `>>>`), and postfix `Result` `?` error propagation
  - C `extern "..." def` FFI declarations, built-in types (`Int`, `Int64`, `Float`, `String`, `Cell`, `MutArray`, `Task`, `Chan`, `MVar`, `Actor`, ...), `Send` concurrency marker, and runtime intrinsics
  - Strings, character literals, escape validation, floats/integers, and `//` & `/* ... */` comments

## Repository Layout

| Path | Description |
| --- | --- |
| `syntaxes/sidra.tmLanguage.json` | Canonical TextMate grammar (`source.sidra`) |
| `language-configuration.json` | Bracket matching, auto-closing pairs, comment toggling, and indentation rules |
| `package.json` | Ready-to-install VS Code / VSCodium / Cursor / Antigravity extension manifest |
| `samples/showcase.sdr` | Runnable, representative Sidra sample module (suitable for Linguist `samples/Sidra/`) |
| `tests/validate_grammar.py` | Schema, `#repository` link, and PCRE/Oniguruma regex portability validator |

## Local Usage (VS Code / Cursor / Antigravity)

Symlink or copy this repository into your editor's extensions directory:

```sh
ln -s "$(pwd)" ~/.vscode/extensions/sidra-lang.sidra-tmlanguage-0.1.0
```

Reload the window and open any `.sdr` file.

## GitHub Linguist Integration Reference

When submitting Sidra to [`github-linguist/linguist`](https://github.com/github-linguist/linguist):

1. Add the `languages.yml` entry:
   ```yaml
   Sidra:
     type: programming
     color: "#d94f70"
     extensions:
     - ".sdr"
     tm_scope: source.sidra
     ace_mode: text
   ```
2. Register this grammar repository:
   ```sh
   script/add-grammar https://github.com/sidra-lang/sidra.tmLanguage
   ```
3. Copy `samples/showcase.sdr` (and a module from [`sidra-lang/sidra.sdr`](https://github.com/sidra-lang/sidra.sdr)) into `samples/Sidra/`.

## Validation

```sh
python3 tests/validate_grammar.py
```

## License

[MIT](LICENSE)
