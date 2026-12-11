#!/usr/bin/env python3
"""Validate syntaxes/sidra.tmLanguage.json for TextMate, VS Code, Shiki, and GitHub Linguist (PCRE + Oniguruma)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRAMMAR_PATH = ROOT / "syntaxes" / "sidra.tmLanguage.json"
LANG_CFG_PATH = ROOT / "language-configuration.json"
PKG_JSON_PATH = ROOT / "package.json"
SHOWCASE_PATH = ROOT / "samples" / "showcase.sdr"


def collect_patterns(node: object, out_regexes: list[tuple[str, str]], out_includes: list[str], path: str = "root") -> None:
    if isinstance(node, dict):
        if "include" in node:
            inc = node["include"]
            assert isinstance(inc, str), f"{path}.include must be a string"
            out_includes.append(inc)
        for key in ("match", "begin", "end", "while"):
            if key in node:
                pat = node[key]
                assert isinstance(pat, str) and pat, f"{path}.{key} must be a non-empty string"
                out_regexes.append((f"{path}.{key}", pat))
        for k, v in node.items():
            if k not in ("match", "begin", "end", "while", "include"):
                collect_patterns(v, out_regexes, out_includes, f"{path}.{k}")
    elif isinstance(node, list):
        for idx, item in enumerate(node):
            collect_patterns(item, out_regexes, out_includes, f"{path}[{idx}]")


def check_pcre_portability(loc: str, pattern: str) -> None:
    # GitHub Linguist compiles TextMate grammars with PCRE, which forbids variable-length lookbehinds.
    # Python's `re.compile` itself enforces fixed-width lookbehinds (`re.error: look-behind requires fixed-width pattern`).
    for lb in re.finditer(r"\(\?<[=!]((?:\\.|\[(?:\\.|[^\]])*\]|[^)])*)\)", pattern):
        body_no_class = re.sub(r"\[(?:\\.|[^\]])*\]", "X", lb.group(1))
        body_no_escaped = re.sub(r"\\.", "X", body_no_class)
        if any(q in body_no_escaped for q in ("*", "+", "?")):
            raise AssertionError(f"Non-fixed-width lookbehind in {loc}: {pattern!r}")
    try:
        re.compile(pattern, re.MULTILINE)
    except re.error as exc:
        raise AssertionError(f"Regex failed compilation at {loc}: {pattern!r} -> {exc}") from exc


def find_rule_pattern(repo: dict, section: str, name_or_substr: str, field: str = "match") -> str:
    node = repo[section]
    if field in node and (node.get("name") == name_or_substr or name_or_substr in node.get("comment", "")):
        return node[field]
    for item in node.get("patterns", []):
        if field in item and (
            item.get("name") == name_or_substr or name_or_substr in item.get("comment", "")
        ):
            return item[field]
    raise KeyError(f"Rule {name_or_substr!r} ({field}) not found in repository.{section}")


def main() -> int:
    grammar = json.loads(GRAMMAR_PATH.read_text(encoding="utf-8"))
    lang_cfg = json.loads(LANG_CFG_PATH.read_text(encoding="utf-8"))
    pkg = json.loads(PKG_JSON_PATH.read_text(encoding="utf-8"))

    assert grammar["name"] == "Sidra"
    assert grammar["scopeName"] == "source.sidra"
    assert grammar["fileTypes"] == ["sdr"]

    assert pkg["contributes"]["languages"][0]["extensions"] == [".sdr"]
    assert pkg["contributes"]["grammars"][0]["scopeName"] == "source.sidra"
    assert lang_cfg["comments"]["lineComment"] == "//"

    repo = grammar.get("repository", {})
    regexes: list[tuple[str, str]] = []
    includes: list[str] = []
    collect_patterns(grammar, regexes, includes)

    for inc in includes:
        if inc.startswith("#"):
            target = inc[1:]
            assert target in repo, f"Broken repository include #{target}"

    for loc, pat in regexes:
        check_pcre_portability(loc, pat)

    # Verify removed/obsolete keywords and types are absent from keyword/type rules
    kw_text = json.dumps(repo["keywords"])
    decl_text = json.dumps(repo["declarations"])
    type_text = json.dumps(repo["types"])
    for removed in ("\\bmod\\b", "|mod|", "|open|", "StrMap", "IntMap", "Arena"):
        assert removed not in kw_text and removed not in decl_text and removed not in type_text, (
            f"Removed legacy token {removed!r} found in grammar"
        )

    showcase = SHOWCASE_PATH.read_text(encoding="utf-8")

    # Smoke-test critical syntax scopes directly from the grammar against samples/showcase.sdr
    expected_checks = [
        ("shebang", repo["shebang"]["match"], "#!/usr/bin/env -S sidra run"),
        ("doc comment", find_rule_pattern(repo, "comments", "comment.line.documentation.sidra", "begin"), "//!"),
        ("extern def", find_rule_pattern(repo, "declarations", "C FFI import"), 'extern "abs" def c_abs'),
        ("extern data", find_rule_pattern(repo, "declarations", "C ABI value struct"), "pub extern data CPoint"),
        ("opaque data", find_rule_pattern(repo, "declarations", "Algebraic data type"), "pub opaque data Counter"),
        ("verified def", find_rule_pattern(repo, "declarations", "Function or value definition"), "pub verified def clamp"),
        ("concept", find_rule_pattern(repo, "declarations", "Unconstrained concept"), "pub concept Semigroup"),
        ("op def", find_rule_pattern(repo, "declarations", "Symbolic operator definition"), "def (<+>)"),
        ("control kw", find_rule_pattern(repo, "keywords", "keyword.control.sidra"), "continue"),
        ("contract kw", find_rule_pattern(repo, "keywords", "keyword.control.contract.sidra"), "requires"),
        ("cell kw", find_rule_pattern(repo, "keywords", "keyword.declaration.sidra"), "cell"),
        ("hex i64", find_rule_pattern(repo, "numbers", "constant.numeric.hex.sidra"), "0xFF_00i64"),
        ("bin i32", find_rule_pattern(repo, "numbers", "constant.numeric.binary.sidra"), "0b1010_0101i32"),
        ("oct", find_rule_pattern(repo, "numbers", "constant.numeric.octal.sidra"), "0o644"),
        ("float f32", find_rule_pattern(repo, "numbers", "constant.numeric.float.sidra"), "2.25e+1f32"),
        ("spread ..", find_rule_pattern(repo, "members", "keyword.operator.spread.sidra"), ".."),
        ("try ?", find_rule_pattern(repo, "operators", "keyword.operator.try.sidra"), "?"),
        ("implies ==>", find_rule_pattern(repo, "operators", "keyword.operator.logical.implication.sidra"), "==>"),
        ("pipe |>", find_rule_pattern(repo, "operators", "keyword.operator.pipe.sidra"), "|>"),
        ("cell write <-", find_rule_pattern(repo, "operators", "keyword.operator.assignment.cell.sidra"), "<-"),
        ("cell read @", find_rule_pattern(repo, "operators", "keyword.operator.deref.cell.sidra"), "@"),
    ]
    for label, pat, expected_substr in expected_checks:
        matches = [m.group(0) for m in re.finditer(pat, showcase, re.MULTILINE)]
        assert any(expected_substr in g for g in matches), (
            f"Pattern {label} ({pat!r}) matched {matches!r}, expected {expected_substr!r}"
        )

    # Contextual keyword negative checks: ensure normal identifiers are not hijacked
    contract_pat = re.compile(find_rule_pattern(repo, "keywords", "keyword.control.contract.sidra"))
    assert contract_pat.search("requires x > 0") is not None
    assert contract_pat.search("requires (x > 0)") is not None
    assert contract_pat.search("cfg.requires") is None
    assert contract_pat.search("requires: Bool") is None
    assert contract_pat.search("let invariant = 1") is None

    exists_pat = re.compile(repo["keywords"]["patterns"][5]["match"])
    assert exists_pat.search("exists (i: Int) -> i > 0") is not None
    assert exists_pat.search("let exists = true") is None
    assert exists_pat.search("obj.exists") is None

    ext_pat = re.compile(find_rule_pattern(repo, "declarations", "C FFI import"))
    assert ext_pat.search('extern ptr noalloc "objc_msgSend" def msgSend') is not None
    assert ext_pat.search("extern noalloc def fast_fn") is not None
    assert ext_pat.search("let ptr = 0") is None
    assert ext_pat.search("def init(x: Int)") is None

    ext_init_pat = re.compile(find_rule_pattern(repo, "declarations", "Static constructor"))
    assert ext_init_pat.search("extern init(100) def setup") is not None
    assert ext_init_pat.search("extern init def setup") is not None

    # Ensure operator section does not swallow empty block comment `(/**/)`
    op_sec_pat = re.compile(find_rule_pattern(repo, "functions", "Operator section"))
    assert op_sec_pat.search("(+) (|>) (<+>)") is not None
    assert op_sec_pat.search("(/**/)") is None

    print(
        f"OK: validated {len(regexes)} regex patterns and {len(includes)} includes in {GRAMMAR_PATH.name} "
        "(PCRE + Oniguruma compatible)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
