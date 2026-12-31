"""KCI-MOTION-05: contract/MOTION_CONTRACT_ANNEX_A_INTERPRETATIONS.md agrees with the task records and the conformance plan.

The annex (named by the contract's Authority line since DRAFT revision 7) maps every interpretation defined in the task records (a table row
"| I-N |" or a paragraph "**I-N (interpretation ...).**" under tasks/) to the contract clauses it reads and to
the conformance IDs that exercise it. An interpretation is identified by its number and its task, because
I-36 is defined twice (KOS-MOTION-003 and KOS-MOTION-005). The test fails when

- an interpretation in the task records has no index row in the annex, or has more than one, or the annex lists
  one that the task records do not define, or a task file refers to an I-number that no task record defines;
- an index row's source file and line do not hold that definition, or the quoted text of a detail entry is not
  the text of the definition, or a detail entry is missing or repeated;
- a row of section 2 is outside I-1 to I-46 or a row of section 3 is inside it (I-45 and I-46 joined section 2 in
  contract revision 8, Owner decision of 2026-12-31);
- a conformance ID cited in the annex is not in contract/CONFORMANCE_TEST_PLAN.md, or one cited as exercising an
  interpretation is not IN_SCOPE in tests/manifest/conformance_manifest.json;
- an ID marked "(PROPOSED)" already exists in the plan or the manifest, or is proposed twice;
- the coverage value and the conformance IDs disagree, or the gap list of section 5 is not exactly the rows
  whose coverage is None or Cited only;
- a test named as "path::test_name" does not exist;
- the contract's Authority line does not name the annex, or does not list as replaced exactly the entries with coverage
  Replaced, or one of them is not an entry of section 4 (an apparent conflict that the Owner decided in favour of the
  clauses), or the line does not defer exactly the entries of section 2 without an exercising ID, or the annex does not
  mark exactly the replaced entries as replaced and the deferred ones as deferred (contract revision 12: the
  implementation follows the clauses in all six conflicts since KOS-MOTION-007, so section 4 defers nothing);
- the contract does not limit exactly the entries with coverage Partial to their normative part, or such an entry
  has no normative part that cites its conformance IDs, does not quote the plan text of each of them exactly, or names
  no informative or deferred part. (The quotation lets a reviewer compare statement and definition; the test cannot
  judge whether an ID proves the statement.)

Standard library only; offline. Software evidence only.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ANNEX = ROOT / "contract" / "MOTION_CONTRACT_ANNEX_A_INTERPRETATIONS.md"
CONTRACT = ROOT / "contract" / "MOTION_CONTRACT.md"
PLAN = ROOT / "contract" / "CONFORMANCE_TEST_PLAN.md"
MANIFEST = ROOT / "tests" / "manifest" / "conformance_manifest.json"
TASKS = ROOT / "tasks"

DEF_TABLE = re.compile(r"^\| (I-\d+) \|")
DEF_PARA = re.compile(r"^\*\*(I-\d+) \(interpretation[^)]*\)\.\*\* ")
REF = re.compile(r"\bI-(\d+)\b")
COVERAGE = ("Exercised", "Partial", "Superseded", "Replaced", "Cited only", "None")
INDEX_ROW = re.compile(r"^\| (I-\d+) \| (KOS-MOTION-\d{3}) \| `([^`:]+):(\d+)` \| ([^|]+) \| ([^|]+) \| (" + "|".join(COVERAGE) + r") \|$")
GAP_ROW = re.compile(r"^\| (I-\d+) \| (KOS-MOTION-\d{3}) \| (None|Cited only) \| ([^|]+) \| ([^|]+) \|$")
DETAIL = re.compile(r"^### (I-\d+) \((KOS-MOTION-\d{3})\)$")
CT = re.compile(r"\bCT-[A-Z]+-\d+\b")
PROPOSED = re.compile(r"\b(CT-[A-Z]+-\d+) \(PROPOSED\)")
PLAN_ROW = re.compile(r"^\| (CT-[A-Z]+-\d+) \|")
OTHER = re.compile(r"`(tests/[\w/]+\.py)::(test_\w+)`")


def num(ident):
    return int(ident.split("-")[1])


def definitions():
    """{(I-N, task): (relative path, line number, line text)} and the list of duplicates within one task."""
    found, dups = {}, []
    for path in sorted(TASKS.rglob("*.md")):
        task = path.relative_to(TASKS).parts[0]
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            m = DEF_TABLE.match(line) or DEF_PARA.match(line)
            if m:
                key = (m.group(1), task)
                if key in found:
                    dups.append(key)
                found[key] = (path.relative_to(ROOT).as_posix(), n, line)
    return found, dups


def references():
    refs = set()
    for path in TASKS.rglob("*.md"):
        refs |= {int(x) for x in REF.findall(path.read_text(encoding="utf-8"))}
    return refs


def sections():
    """{section number: list of lines} for the "## N." sections of the annex."""
    out, cur = {}, None
    for line in ANNEX.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+)\. ", line)
        if m:
            cur = int(m.group(1))
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def index_rows():
    rows = []
    for sec, lines in sections().items():
        for line in lines:
            m = INDEX_ROW.match(line)
            if m:
                rows.append(dict(sec=sec, id=m.group(1), task=m.group(2), path=m.group(3), line=int(m.group(4)),
                                 clauses=m.group(5), cts=m.group(6), cov=m.group(7)))
    return rows


def details():
    """{(I-N, task): [quoted lines, ...]} for the detail entries, plus the list of keys seen more than once."""
    out, dups, cur = {}, [], None
    for line in ANNEX.read_text(encoding="utf-8").splitlines():
        m = DETAIL.match(line)
        if m:
            cur = (m.group(1), m.group(2))
            if cur in out:
                dups.append(cur)
            out[cur] = []
        elif line.startswith("## "):
            cur = None
        elif cur is not None and line.startswith("> "):
            out[cur].append(line[2:])
    return out, dups


def plan_ids():
    return {m.group(1) for line in PLAN.read_text(encoding="utf-8").splitlines() for m in [PLAN_ROW.match(line)] if m}


def plan_texts():
    """{conformance ID: the text of its "Test" column in the plan}."""
    rows = [re.match(r"^\| (CT-[A-Z]+-\d+) \| (.+?) \| ", line) for line in PLAN.read_text(encoding="utf-8").splitlines()]
    return {m.group(1): m.group(2) for m in rows if m}


def manifest_status():
    return {e["id"]: e["status"] for e in json.loads(MANIFEST.read_text(encoding="utf-8"))["entries"]}


def entries_by_task(text):
    """{(I-N, task)} for a list such as "I-1 and I-4 of KOS-MOTION-003; I-42 of KOS-MOTION-004"."""
    out = set()
    for group in text.split(";"):
        task = re.search(r" of (KOS-MOTION-\d{3})$", group.strip())
        if task is None:
            raise AssertionError(f"no task named in: {group}")
        out |= {(f"I-{n}", task.group(1)) for n in REF.findall(group)}
    return out


def authority_line():
    lines = [x for x in CONTRACT.read_text(encoding="utf-8").splitlines() if x.startswith("Authority: ")]
    if len(lines) != 1:
        raise AssertionError(f"expected one Authority line, found {len(lines)}")
    return lines[0]


def deferred_by_contract(authority, section):
    """{(I-N, task)} that the Authority line defers for the given annex section (5), or replaces (4)."""
    word = "Replaced" if section == 4 else "Deferred"
    m = re.search(rf"{word} [^.:]*\(annex section {section}\)[^.:]*: ([^.]*)\.", authority)
    if m is None:
        raise AssertionError(f"the Authority line has no sentence for the entries of annex section {section}")
    return entries_by_task(m.group(1))


def conflict_entries():
    """The entries of section 4: the second column holds "I-N[, I-N] (task)"."""
    out = set()
    for line in sections()[4]:
        if re.match(r"^\| \d+ \|", line):
            cell = line.split("|")[2]
            out |= {(f"I-{n}", re.search(r"KOS-MOTION-\d{3}", cell).group(0)) for n in REF.findall(cell)}
    return out


def replaced_entries():
    """The entries of section 2 that the implementation no longer follows (coverage Replaced)."""
    return {(r["id"], r["task"]) for r in index_rows() if r["sec"] == 2 and r["cov"] == "Replaced"}


def partial_entries():
    """The entries of section 2 that the listed conformance IDs exercise only in part."""
    return {(r["id"], r["task"]) for r in index_rows() if r["sec"] == 2 and r["cov"] == "Partial"}


def uncovered_entries():
    """The entries of section 2 that no conformance ID exercises (section 5 lists them)."""
    return {(r["id"], r["task"]) for r in index_rows() if r["sec"] == 2 and r["cov"] in ("None", "Cited only")}


class TestInterpretationAnnex(unittest.TestCase):
    def test_no_interpretation_is_defined_twice_in_one_task(self):
        self.assertEqual(definitions()[1], [])

    def test_every_interpretation_has_exactly_one_index_row(self):
        defs, _ = definitions()
        keys = [(r["id"], r["task"]) for r in index_rows()]
        self.assertEqual(sorted({k for k in keys if keys.count(k) > 1}), [], "listed more than once")
        self.assertEqual(sorted(set(defs) - set(keys)), [], "defined in the task records but not in the annex")
        self.assertEqual(sorted(set(keys) - set(defs)), [], "in the annex but not defined in the task records")

    def test_every_i_number_a_task_file_refers_to_is_defined(self):
        defined = {num(i) for i, _ in definitions()[0]}
        self.assertEqual(sorted(references() - defined), [])

    def test_the_source_line_holds_the_definition(self):
        defs, _ = definitions()
        for r in index_rows():
            with self.subTest(interpretation=r["id"], task=r["task"]):
                path, line, _ = defs[(r["id"], r["task"])]
                self.assertEqual((r["path"], r["line"]), (path, line))

    def test_every_detail_entry_quotes_its_definition(self):
        defs, _ = definitions()
        quoted, dups = details()
        self.assertEqual(dups, [])
        self.assertEqual(sorted(quoted), sorted(defs))
        for key, lines in quoted.items():
            with self.subTest(interpretation=key):
                self.assertEqual(len(lines), 1, "one quoted line")
                self.assertGreater(len(lines[0]), 20)
                self.assertIn(lines[0], defs[key][2])

    def test_section_two_holds_the_named_range_and_section_three_the_rest(self):
        for r in index_rows():
            with self.subTest(interpretation=r["id"], task=r["task"]):
                self.assertIn(r["sec"], (2, 3))
                self.assertEqual(r["sec"] == 2, num(r["id"]) <= 46)

    def test_cited_conformance_ids_exist_and_exercising_ones_are_in_scope(self):
        text = ANNEX.read_text(encoding="utf-8")
        proposed = set(PROPOSED.findall(text))
        plan, status = plan_ids(), manifest_status()
        self.assertEqual(sorted(set(CT.findall(text)) - proposed - plan), [], "not in the conformance plan")
        for r in index_rows():
            ids = CT.findall(r["cts"])
            with self.subTest(interpretation=r["id"], task=r["task"]):
                self.assertEqual([i for i in ids if status.get(i) != "IN_SCOPE"], [])

    def test_proposed_ids_are_new_and_proposed_once(self):
        text = ANNEX.read_text(encoding="utf-8")
        gap_lines = sections()[5]
        proposed = [p for line in gap_lines for p in PROPOSED.findall(line)]
        self.assertEqual(len(proposed), len(set(proposed)))
        taken = plan_ids() | set(manifest_status())
        self.assertEqual(sorted(set(PROPOSED.findall(text)) & taken), [])
        self.assertEqual(sorted(set(PROPOSED.findall(text)) - set(proposed)), [], "every proposal is in the gap list")

    def test_coverage_agrees_with_the_conformance_ids(self):
        for r in index_rows():
            exercising = r["cts"].strip()
            with self.subTest(interpretation=r["id"], task=r["task"], coverage=r["cov"]):
                if r["cov"] in ("None", "Cited only"):
                    self.assertTrue(exercising.startswith("—"), "no exercising ID")
                    self.assertEqual(r["cov"] == "Cited only", bool(CT.findall(exercising)))
                else:
                    self.assertTrue(CT.findall(exercising))

    def test_the_gap_list_is_exactly_the_rows_without_an_exercising_id(self):
        gaps = [(m.group(1), m.group(2), m.group(3)) for line in sections()[5] for m in [GAP_ROW.match(line)] if m]
        self.assertEqual(len(gaps), len(set(gaps)))
        expected = {(r["id"], r["task"], r["cov"]) for r in index_rows() if r["cov"] in ("None", "Cited only")}
        self.assertEqual(set(gaps), expected)

    def test_named_tests_exist(self):
        named = OTHER.findall(ANNEX.read_text(encoding="utf-8"))
        self.assertTrue(named)
        for path, name in named:
            with self.subTest(test=f"{path}::{name}"):
                f = ROOT / path
                self.assertTrue(f.is_file())
                self.assertIn(f"def {name}(", f.read_text(encoding="utf-8"))

    def test_the_contract_names_the_annex_and_defers_the_open_entries(self):
        authority = authority_line()
        self.assertIn(f"]({ANNEX.name}) is part of this contract", authority)
        replaced = replaced_entries()
        self.assertTrue(replaced)
        self.assertEqual(replaced - conflict_entries(), set(), "only an entry of section 4 is replaced")
        self.assertNotRegex(authority, r"Deferred [^.:]*\(annex section 4\)", "section 4 defers nothing since revision 12")
        for section, expected in ((4, replaced), (5, uncovered_entries())):
            with self.subTest(section=section):
                self.assertTrue(expected)
                self.assertEqual(deferred_by_contract(authority, section), expected)

    def test_the_two_i36_entries_are_told_apart(self):
        """I-36 is defined by two tasks; only the KOS-MOTION-005 one is replaced. Naming the other one must not match."""
        tasks = {}
        for ident, task in definitions()[0]:
            tasks.setdefault(ident, set()).add(task)
        self.assertEqual({i: t for i, t in tasks.items() if len(t) > 1}, {"I-36": {"KOS-MOTION-003", "KOS-MOTION-005"}})
        authority, expected = authority_line(), replaced_entries()
        self.assertIn(("I-36", "KOS-MOTION-005"), expected)
        self.assertNotIn(("I-36", "KOS-MOTION-003"), expected)
        wrong = deferred_by_contract(authority.replace("of KOS-MOTION-005", "of KOS-MOTION-003"), 4)
        self.assertEqual({i for i, _ in wrong}, {i for i, _ in expected}, "the same numbers")
        self.assertNotEqual(wrong, expected, "but not the same entries")
        with self.assertRaises(AssertionError):
            entries_by_task("I-36")

    def test_partial_entries_are_normative_only_in_their_exercised_part(self):
        authority, partial = authority_line(), partial_entries()
        self.assertTrue(partial)
        self.assertEqual(partial & (replaced_entries() | uncovered_entries()), set())
        m = re.search(r"Normative only in the normative part [^.:]*\(coverage Partial\): ([^.]*)\. "
                      r"Their informative and deferred parts are not normative\.", authority)
        self.assertIsNotNone(m, "the sentence that limits the Partial entries")
        self.assertEqual(entries_by_task(m.group(1)), partial)
        parts, quoted, cur = {}, {}, None
        for line in ANNEX.read_text(encoding="utf-8").splitlines():
            d = DETAIL.match(line)
            if d:
                cur = (d.group(1), d.group(2))
            m = re.match(r"^- (Normative|Informative|Deferred) part: (.+)$", line)
            if m:
                self.assertNotIn(m.group(1), parts.setdefault(cur, {}), f"{cur}: one line per part")
                parts[cur][m.group(1)] = m.group(2)
            m = re.match(r"^- Plan text of (CT-[A-Z]+-\d+): (.+)$", line)
            if m:
                self.assertNotIn(m.group(1), quoted.setdefault(cur, {}), f"{cur}: quoted once")
                quoted[cur][m.group(1)] = m.group(2)
        self.assertEqual(set(parts), partial)
        self.assertEqual(set(quoted), partial)
        texts = plan_texts()
        cited = {(r["id"], r["task"]): set(CT.findall(r["cts"])) for r in index_rows()}
        for key, entry in parts.items():
            with self.subTest(interpretation=key):
                self.assertIn("Normative", entry)
                self.assertGreater(len(entry), 1, "names what is not normative")
                self.assertEqual(set(CT.findall(entry["Normative"])), cited[key], "cites the entry's conformance IDs")
                self.assertEqual(quoted[key], {i: texts[i] for i in cited[key]}, "quotes the plan text of each ID")
                for part in ("Informative", "Deferred"):
                    self.assertEqual(CT.findall(entry.get(part, "")), [], f"{part}: no conformance ID exercises it")

    def test_exactly_the_deferred_entries_are_marked_deferred(self):
        replaced, uncovered = replaced_entries(), uncovered_entries()
        self.assertEqual(replaced & uncovered, set())
        expected = {key: ["- Normative effect: none, replaced (section 4)"] for key in replaced}
        expected.update({key: ["- Normative effect: none, deferred (section 5)"] for key in uncovered})
        marked, cur = {}, None
        for line in ANNEX.read_text(encoding="utf-8").splitlines():
            m = DETAIL.match(line)
            if m:
                cur = (m.group(1), m.group(2))
            elif line.startswith("- Normative effect: "):
                marked.setdefault(cur, []).append(line)
        self.assertEqual(marked, expected)


if __name__ == "__main__":
    unittest.main()
