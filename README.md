# sidra.tmLanguage

TextMate syntax highlighting grammar (`source.sidra`) and editor language configuration for the **Sidra** programming language (`.sdr`), compatible with **GitHub Linguist**, **VS Code**, **TextMate 2**, **Sublime Text**, and **Shiki / Starry Night**.

## Highlights

- **Canonical extension & scope**: `.sdr` (`scopeName`: `source.sidra`, `firstLineMatch` for `#!/usr/bin/env -S sidra run`)
- **PCRE + Oniguruma portable**: Every pattern uses fixed-width lookbehinds and portable regex syntax so it compiles cleanly under both GitHub Linguist's PCRE grammar compiler and VS Code / TextMate / Shiki's Oniguruma engine.
- **Full Sidra language coverage**:
  - Path-as-module imports (`use`, `pub use`, `as`), `pub opaque data`, `data` / `type`, open `concept` & `instance` declarations, and Generic deriving (`: Eq, Ord`)
  - Mutable cells (`cell`, `@`, `<-`), loops (`for ... in`, `while`, `break`, `continue`), record update / rest (`..`), and postfix `Result`/`Option` `?` propagation
  - SMT contract verification (`verified def`, `requires`, `ensures`, `invariant`, `decreases`, `forall`, `exists`, `==>`, `<==>`, `assert`, `assume`, `old`)
  - C FFI (`extern [ptr] [noalloc] ["sym"] def`, `extern data`, `extern init[(prio)] def`), legacy closure/region modes (`$Scoped`, `$Shared`, `$Local`), and built-in types (`Int`, `Int32`, `Int64`, `UInt16`, `Float`, `Float32`, `Ptr`, `ForeignPtr`, `ScopedPtr`, `GCHandle`, `CFnPtr`, `Simd`, `Mask`, `CArray`, `Cell`, `MutArray`, `ImmArray`, `Vec`, `Map`, `Bytes`, `Task`, `Chan`, `MVar`, `Actor`, ...)
  - Symbolic operator definitions (`def (<+>)(...)`), operator sections (`(+)`, `(~)`, `(|>)`), pipeline `|>`, bitwise shifts (`<<`, `>>`, `>>>`), and custom symbolic operators
  - Radix & suffixed numeric literals (`0x`, `0o`, `0b`, `_` separators, `i32`/`i64`/`f32` suffixes), strings, char literals, escape validation, Unix shebangs (`#!`), `///`/`//!` doc comments, `//` line comments, and `/* ... */` block comments

## Repository Layout

| Path | Description |
| --- | --- |
| `syntaxes/sidra.tmLanguage.json` | Canonical TextMate grammar (`source.sidra`) |
| `language-configuration.json` | Bracket matching, auto-closing pairs, comment toggling, and indentation rules |
| `package.json` | Ready-to-install VS Code / VSCodium / Cursor / Antigravity extension manifest |
| `samples/showcase.sdr` | Runnable, representative Sidra sample module (suitable for Linguist `samples/Sidra/`) |
| `tests/validate_grammar.py` | Schema, `#repository` link, contextual keyword, and PCRE/Oniguruma regex portability validator |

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
