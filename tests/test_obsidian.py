"""Obsidian vault export: dependency representation, note content,
file names and links, YAML, index notes, reproducibility, real data
and the command line.

Small fixtures are written as CSV text so every test states its own
data. PyYAML is optional: when it is installed the frontmatter is also
parsed with it, otherwise those checks are skipped.
"""

import contextlib
import csv
import io
import os
import re
import shutil
import tempfile
import unittest

import helpers
from helpers import Base

from rdtree import data, settings
from rdtree import export_obsidian as ob

import test_cli

try:
    import yaml
except ImportError:  # optional
    yaml = None

COLUMNS = [
    "Tech_ID", "Domain_code", "Tier", "Domain", "Name", "Description",
    "Type", "Module", "Category", "Path", "Unit_ID", "Flavour_text",
    "DepGroup1", "DepGroup2", "DepGroup3", "DepGroup4", "Remarks",
]
LINK = re.compile(r"\[\[([^\]]+)\]\]")


def entity(tech_id, deps=(), **fields):
    row = dict.fromkeys(COLUMNS, "")
    code, tier = tech_id.split(".")[0], tech_id.split(".")[1]
    row.update(
        Tech_ID=tech_id, Domain_code=code, Tier=tier,
        Domain={"A": "Air", "L": "Land"}.get(code, "Air"),
        Name=f"Name {tech_id}", Description="Some text.",
        Type="Upgrade", Module="CORE",
    )
    for number, dep in enumerate(deps, start=1):
        row[f"DepGroup{number}"] = dep
    row.update(fields)
    return row


def cluster(tech_id, deps=()):
    """X.<domain code>.<tier>: the cluster row of that domain and tier."""
    _, code, tier = tech_id.split(".")
    return entity(
        tech_id, deps, Category="CLUSTER", Type="Dependency",
        Module="", Name="Cluster dependency item", Description="",
        Domain_code=code, Tier=str(int(tier)),
        Domain={"A": "Air", "L": "Land"}[code],
    )


def write_csv(directory, rows, name="t.csv"):
    path = os.path.join(directory, name)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    return path


def split_note(text):
    """(frontmatter text, body text)."""
    _, front, body = text.split("---\n", 2)
    return front, body


class VaultBase(Base):
    """Exports a list of rows into a scratch vault."""

    def setUp(self):
        super().setUp()
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.vault = os.path.join(self.tmp, "vault")

    def export(self, rows):
        path = write_csv(self.tmp, rows)
        loaded = data.load_data(path)
        graph = data.build_graph(loaded)
        with quiet():
            summary = ob.export_vault(loaded, graph, self.vault, "t.csv")
        return summary

    def folder(self, kind="entities_folder"):
        return os.path.join(self.vault, settings.obsidian[kind])

    def notes(self):
        """{file name without .md: text} of the technology notes."""
        folder = self.folder()
        return {
            name[:-3]: read(os.path.join(folder, name))
            for name in sorted(os.listdir(folder))
            if name.endswith(".md")
        }

    def note(self, tech_id):
        for name, text in self.notes().items():
            if name.split(" ")[0] == tech_id:
                return text
        self.fail(f"no note for {tech_id}")

    def body_groups(self, tech_id):
        """[(heading, [linked file names])] of the Dependencies section."""
        _, body = split_note(self.note(tech_id))
        groups = []
        for part in re.split(r"(?m)^### ", body)[1:]:
            heading = part.split("\n", 1)[0]
            groups.append((heading, LINK.findall(part)))
        return groups

    def assert_no_dangling_links(self):
        existing = set()
        for kind in ("entities_folder", "index_folder"):
            for name in os.listdir(self.folder(kind)):
                existing.add(name[:-3])
        existing.add("README")
        for kind in ("entities_folder", "index_folder"):
            for name in os.listdir(self.folder(kind)):
                for target in LINK.findall(
                        read(os.path.join(self.folder(kind), name))):
                    self.assertIn(target, existing, f"{name} -> {target}")


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


@contextlib.contextmanager
def quiet():
    with contextlib.redirect_stdout(io.StringIO()), helpers.quiet_stderr():
        yield


# ── 1-5: how dependencies are represented ───────────────────────────

class DependencyRepresentationTest(VaultBase):

    def test_separate_groups_are_and(self):
        self.export([entity("A.1.01"), entity("A.1.02"),
                     entity("A.2.01", ["A.1.01", "A.1.02"])])
        self.assertEqual(
            [(h, len(l)) for h, l in self.body_groups("A.2.01")],
            [("Requirement group 1 — required", 1),
             ("Requirement group 2 — required", 1)],
        )

    def test_pipe_inside_a_group_is_or(self):
        self.export([entity("A.1.01"), entity("A.1.02"),
                     entity("A.2.01", ["A.1.01|A.1.02"])])
        groups = self.body_groups("A.2.01")
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0][0], "Requirement group 1 — any one")
        self.assertEqual(
            groups[0][1], ["A.1.01 Name A.1.01", "A.1.02 Name A.1.02"])

    def test_or_group_and_required_group_together(self):
        # (A.1.01|A.1.02) AND L.1.01
        self.export([entity("A.1.01"), entity("A.1.02"), entity("L.1.01"),
                     entity("A.2.01", ["A.1.01|A.1.02", "L.1.01"])])
        self.assertEqual(
            [(h, len(l)) for h, l in self.body_groups("A.2.01")],
            [("Requirement group 1 — any one", 2),
             ("Requirement group 2 — required", 1)],
        )

    def test_dependency_on_a_cluster_is_an_or_group_of_members(self):
        rows = [entity("A.1.01"), entity("A.1.02"), entity("A.1.03"),
                cluster("X.A.01"),
                entity("A.2.01", ["X.A.01"]) ]
        self.export(rows)
        groups = self.body_groups("A.2.01")
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0][0], "Requirement group 1 — any one")
        self.assertEqual(
            groups[0][1],
            [f"A.1.0{n} Name A.1.0{n}" for n in (1, 2, 3)],
        )
        self.assertIn("any member of Air tier 1", self.note("A.2.01"))

    def test_dependency_of_a_cluster_applies_to_every_member(self):
        # X.A.02 requires A.1.01, so A.2.01 and A.2.02 both do.
        rows = [entity("A.1.01"),
                cluster("X.A.02", ["A.1.01"]),
                entity("A.2.01"), entity("A.2.02")]
        self.export(rows)
        for tech_id in ("A.2.01", "A.2.02"):
            groups = self.body_groups(tech_id)
            self.assertEqual(
                groups, [("Requirement group 1 — required",
                          ["A.1.01 Name A.1.01"])], tech_id)
            self.assertIn("applies to every member", self.note(tech_id))

    def test_own_groups_come_before_inherited_groups(self):
        rows = [entity("A.1.01"), entity("A.1.02"),
                cluster("X.A.02", ["A.1.01"]),
                entity("A.2.01", ["A.1.02"])]
        self.export(rows)
        groups = self.body_groups("A.2.01")
        self.assertEqual(groups[0][1], ["A.1.02 Name A.1.02"])
        self.assertEqual(groups[1][1], ["A.1.01 Name A.1.01"])

    def test_cluster_inside_an_or_group_is_merged_without_duplicates(self):
        rows = [entity("A.1.01"), entity("A.1.02"), entity("L.1.01"),
                cluster("X.A.01"),
                entity("A.2.01", ["X.A.01|L.1.01|A.1.01"])]
        self.export(rows)
        groups = self.body_groups("A.2.01")
        self.assertEqual(len(groups), 1)
        self.assertEqual(
            groups[0][1],
            ["A.1.01 Name A.1.01", "A.1.02 Name A.1.02",
             "L.1.01 Name L.1.01"],
        )
        self.assertIn("includes every member of Air tier 1",
                      self.note("A.2.01"))


# ── 6-8: what a note contains ───────────────────────────────────────

class EntityContentTest(VaultBase):

    def test_cluster_rows_get_no_note_and_no_link(self):
        summary = self.export([entity("A.1.01"), cluster("X.A.01"),
                               entity("A.2.01", ["X.A.01"])])
        self.assertEqual(summary["notes"], 2)
        names = " ".join(self.notes())
        self.assertNotIn("X.A.01", names)
        for text in self.notes().values():
            self.assertNotIn("X.A.01", " ".join(LINK.findall(text)))
        for name in os.listdir(self.folder("index_folder")):
            self.assertNotIn(
                "X.A.01", read(os.path.join(self.folder("index_folder"),
                                            name)))

    def test_every_other_category_and_type_gets_a_note(self):
        rows = [
            entity("A.1.01", Category="KEYSTONE", Type="Facility"),
            entity("A.1.02", Category="RCENTRE", Type="Base"),
            entity("A.1.03", Category="RESOURCE", Type="Unit"),
            entity("A.1.04", Type="Placeholder", Module=""),
        ]
        self.assertEqual(self.export(rows)["notes"], 4)

    def test_frontmatter_fields_and_lists(self):
        self.export([entity(
            "A.1.01", Path="FIGHTER, TBOMBER", Unit_ID="Fighters, Tactical Bombers",
            Category="KEYSTONE", Module="NUCLEAR", Type="Facility")])
        front, _ = split_note(self.note("A.1.01"))
        for expected in (
            'tech_id: "A.1.01"', 'domain_code: "A"', "tier: 1",
            'domain: "Air"', 'name: "Name A.1.01"', 'type: "Facility"',
            'module: "NUCLEAR"', 'category: "KEYSTONE"',
            '  - "FIGHTER"', '  - "TBOMBER"',
            '  - "Fighters"', '  - "Tactical Bombers"',
            "dependencies: []",
            "  - domain/air", "  - tier/1", "  - module/nuclear",
            "  - type/facility",
        ):
            self.assertIn(expected, front.split("\n"), expected)

    def test_empty_lists_and_values_stay_valid(self):
        self.export([entity("A.1.01", Module="", Category="")])
        front, _ = split_note(self.note("A.1.01"))
        self.assertIn("path: []", front)
        self.assertIn("unit_id: []", front)
        self.assertNotIn("module/", front)

    def test_empty_sections_are_omitted(self):
        self.export([entity("A.1.01", Description="", Flavour_text="",
                            Remarks="")])
        _, body = split_note(self.note("A.1.01"))
        for heading in ("## Description", "## Flavour text",
                        "## Dependencies", "## Remarks"):
            self.assertNotIn(heading, body)

    def test_all_sections_in_order(self):
        self.export([entity("A.1.01"),
                     entity("A.2.01", ["A.1.01"], Flavour_text="Flavour.",
                            Remarks="Remark.")])
        _, body = split_note(self.note("A.2.01"))
        order = [body.index(h) for h in (
            "## Description", "## Flavour text", "## Dependencies",
            "## Remarks")]
        self.assertEqual(order, sorted(order))

    def test_text_cannot_create_links_or_headings(self):
        self.export([entity("A.1.01", Description="See [[A.1.02]] now.",
                            Remarks="# not a heading\nline two")])
        _, body = split_note(self.note("A.1.01"))
        self.assertEqual(LINK.findall(body), [])
        self.assertNotIn("\n# not a heading", body)
        self.assertIn("line two", body)

    def test_duplicate_id_warns_and_later_row_wins(self):
        rows = [entity("A.1.01", Name="First"), entity("A.1.01", Name="Second")]
        path = write_csv(self.tmp, rows)
        loaded = data.load_data(path)
        graph = data.build_graph(loaded)
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            ob.export_vault(loaded, graph, self.vault)
        self.assertIn("duplicate Tech_ID 'A.1.01'", err.getvalue())
        self.assertEqual(list(self.notes()), ["A.1.01 Second"])


# ── 9-10: names and links ───────────────────────────────────────────

class FilenamesAndLinksTest(VaultBase):

    def test_name_is_id_plus_sanitised_name(self):
        self.assertEqual(
            ob.build_filename("P.3.GO", "Germany: Occultism: Ahnenerbe"),
            "P.3.GO Germany - Occultism - Ahnenerbe")
        self.assertEqual(
            ob.build_filename("A.1.01", 'a/b\\c*d?e"f<g>h|i#j^k[l]m'),
            "A.1.01 a b c d e f g h i j k l m")

    def test_unicode_is_normalised_and_kept(self):
        composed = ob.build_filename("A.1.01", "Café Ölförsörjning")
        self.assertEqual(composed, "A.1.01 Café Ölförsörjning")

    def test_long_names_are_cut_by_bytes_and_keep_the_id(self):
        name = ob.build_filename("A.1.01", "é" * 300)
        self.assertLessEqual(len(name.encode("utf-8")), ob.MAX_FILENAME_BYTES)
        self.assertTrue(name.startswith("A.1.01 "))
        name.encode("utf-8").decode("utf-8")  # still valid UTF-8

    def test_trailing_dots_and_spaces_are_dropped(self):
        self.assertEqual(ob.build_filename("A.1.01", "Name. . "),
                         "A.1.01 Name")

    def test_same_name_different_case_never_collide(self):
        rows = [entity("A.1.01", Name="Same"), entity("a.1.01", Name="same")]
        # The two IDs differ only in case: names must still differ.
        names = ob.assign_filenames(ob.collect_entities(rows))
        lowered = [n.lower() for n in names.values()]
        self.assertEqual(len(set(lowered)), 2)

    def test_empty_name_gets_a_valid_file(self):
        self.export([entity("A.1.01", Name="")])
        self.assertEqual(list(self.notes()), ["A.1.01"])

    def test_no_dangling_links_anywhere(self):
        self.export([
            entity("A.1.01", Name="Odd: name [x] #1"),
            entity("A.1.02"), cluster("X.A.01"),
            entity("A.2.01", ["X.A.01", "A.1.01|A.1.02"]),
            cluster("X.A.02", ["A.1.01"]), entity("A.2.02"),
        ])
        self.assert_no_dangling_links()

    def test_unknown_dependency_aborts_before_writing(self):
        loaded = data.load_data(write_csv(self.tmp, [entity("A.1.01")]))
        graph = data.build_graph(loaded)
        graph["edges"].append(data.create_edge(
            data.create_endpoint("A.9.99", None),
            data.create_endpoint("A.1.01", None), "AND"))
        with self.assertRaises(ValueError):
            ob.export_vault(loaded, graph, self.vault)
        self.assertFalse(os.path.exists(self.vault))


# ── 11: YAML ────────────────────────────────────────────────────────

class YamlTest(VaultBase):

    NASTY = 'He said "hi" \\ back\\slash\tTab\nnew line ​ zero-width # x: y'

    def test_yaml_string_escapes(self):
        text = ob.yaml_string(self.NASTY)
        self.assertNotIn("\n", text)
        self.assertNotIn("\t", text)
        self.assertNotIn("​", text)
        self.assertIn('\\"hi\\"', text)

    @unittest.skipUnless(yaml, "PyYAML not installed")
    def test_frontmatter_parses_and_round_trips(self):
        self.export([entity("A.1.01"), entity("A.1.02"),
                     entity("A.2.01", ["A.1.01|A.1.02", "A.1.01"],
                            Name=self.NASTY, Module="NUCLEAR",
                            Path="A, B", Unit_ID="U1")])
        front, _ = split_note(self.note("A.2.01"))
        parsed = yaml.safe_load(front)
        self.assertEqual(parsed["name"], self.NASTY)
        self.assertEqual(parsed["tech_id"], "A.2.01")
        self.assertEqual(parsed["tier"], 2)
        self.assertEqual(parsed["path"], ["A", "B"])
        self.assertEqual(parsed["unit_id"], ["U1"])
        self.assertEqual(
            [(g["mode"], g["alternatives"]) for g in parsed["dependencies"]],
            [("any one", ["A.1.01", "A.1.02"]), ("required", ["A.1.01"])])

    @unittest.skipUnless(yaml, "PyYAML not installed")
    def test_every_note_parses_even_with_hostile_values(self):
        hostile = ['- dash', "'", "{a: b}", "null", "yes", "0123", "a: b",
                   "[x]", "!tag", "&anchor", "*alias", "%dir", "@at", "`bt"]
        rows = [entity(f"A.1.{n:02d}", Name=v, Path=v, Unit_ID=v)
                for n, v in enumerate(hostile, start=1)]
        self.export(rows)
        for text in self.notes().values():
            parsed = yaml.safe_load(split_note(text)[0])
            self.assertIsInstance(parsed["name"], str)
            self.assertIsInstance(parsed["tech_id"], str)


# ── 12: index notes ─────────────────────────────────────────────────

class IndexNotesTest(VaultBase):

    def setUp(self):
        super().setUp()
        self.export([
            entity("A.1.01", Path="FIGHTER"),
            entity("A.10.01", Path="FIGHTER, TBOMBER"),
            entity("A.2.01", Module="NUCLEAR"),
            entity("L.1.01", Module=""),
            cluster("X.A.01"),
        ])

    def index(self, title):
        return read(os.path.join(self.folder("index_folder"), title + ".md"))

    def test_all_index_notes_exist(self):
        self.assertEqual(
            sorted(os.listdir(self.folder("index_folder"))),
            sorted(t + ".md" for t in ob.INDEX_NOTES))

    def test_all_technologies_is_in_natural_order(self):
        links = LINK.findall(self.index("All Technologies"))
        self.assertEqual([l.split(" ")[0] for l in links],
                         ["A.1.01", "A.2.01", "A.10.01", "L.1.01"])

    def test_grouping_notes(self):
        self.assertIn("## Tier 1", self.index("Tiers"))
        self.assertIn("## NUCLEAR", self.index("Modules"))
        self.assertIn("## (no module)", self.index("Modules"))
        paths = self.index("Paths")
        self.assertEqual(paths.count("## FIGHTER"), 1)
        self.assertEqual(paths.count("[[A.10.01 "), 2)  # FIGHTER and TBOMBER
        self.assertLess(self.index("Domains").index("## Air"),
                        self.index("Domains").index("## Land"))

    def test_domains_note_shows_the_sheet_descriptions(self):
        path = write_csv(self.tmp, [entity("A.1.01"), entity("L.1.01")],
                         name="desc.csv")
        loaded = data.load_data(path)
        graph = data.attach_domain_descriptions(
            data.build_graph(loaded),
            [{"Domain_code": "A", "Domain": "Air",
              "Description": "Planes [[not a link]]."}])
        with quiet():
            ob.export_vault(loaded, graph, self.vault, "t.csv")
        text = self.index("Domains")
        air = text.index("## Air")
        self.assertLess(air, text.index("Planes"))
        self.assertLess(text.index("Planes"), text.index("[[A.1.01"))
        self.assertIn("\\[\\[not a link\\]\\]", text)
        land = text.split("## Land", 1)[1]
        self.assertTrue(land.lstrip().startswith("- [["))

    def test_readme_exists_and_explains_and_or(self):
        text = read(os.path.join(self.vault, "README.md"))
        self.assertIn("ANDed", text)
        self.assertIn("any one", text)


# ── 13: reproducibility and ownership ───────────────────────────────

class ReproducibilityTest(VaultBase):

    ROWS = [entity("A.1.01"), entity("A.2.01", ["A.1.01"])]

    def snapshot(self):
        result = {}
        for base, _, files in os.walk(self.vault):
            for name in files:
                path = os.path.join(base, name)
                result[os.path.relpath(path, self.vault)] = (
                    read(path), os.stat(path).st_mtime_ns)
        return result

    def test_second_run_changes_nothing(self):
        first = self.export(self.ROWS)
        before = self.snapshot()
        second = self.export(self.ROWS)
        self.assertGreater(first["written"], 0)
        self.assertEqual(second["written"], 0)
        self.assertEqual(second["unchanged"], first["written"])
        self.assertEqual(self.snapshot(), before)  # content and mtime

    def test_files_use_lf_and_utf8(self):
        self.export(self.ROWS)
        for base, _, files in os.walk(self.vault):
            for name in files:
                with open(os.path.join(base, name), "rb") as handle:
                    raw = handle.read()
                self.assertNotIn(b"\r", raw)
                raw.decode("utf-8")

    def test_removed_technology_removes_only_its_note(self):
        self.export(self.ROWS)
        foreign = os.path.join(self.vault, ".obsidian", "app.json")
        os.makedirs(os.path.dirname(foreign))
        mine = os.path.join(self.folder(), "My own.txt")
        stale = os.path.join(self.folder(), "A.9.99 Old.md")
        for path, text in ((foreign, "{}"), (mine, "keep"), (stale, "old")):
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)

        summary = self.export([entity("A.1.01")])

        self.assertEqual(summary["removed"], 2)  # A.2.01 and the stale one
        self.assertEqual(list(self.notes()), ["A.1.01 Name A.1.01"])
        self.assertTrue(os.path.exists(foreign))
        self.assertTrue(os.path.exists(mine))  # not a .md file

    def test_order_of_rows_does_not_change_the_notes(self):
        self.export(self.ROWS)
        a = self.notes()
        shutil.rmtree(self.vault)
        self.export(list(reversed(self.ROWS)))
        self.assertEqual(self.notes(), a)


# ── 14: the real Tech List ──────────────────────────────────────────

@unittest.skipUnless(os.path.isfile(helpers.REAL), "real Tech List missing")
class RealDataIntegrationTest(VaultBase):

    def setUp(self):
        super().setUp()
        self.rows = data.load_data(helpers.REAL)
        self.graph = data.build_graph(self.rows)
        with quiet():
            self.summary = ob.export_vault(
                self.rows, self.graph, self.vault, "real")

    def test_one_note_per_non_cluster_row(self):
        expected = [r for r in self.rows if r["Category"] != "CLUSTER"]
        self.assertEqual(self.summary["notes"], len(expected))
        self.assertEqual(len(self.notes()), len(expected))
        self.assertEqual(
            {n.split(" ")[0] for n in self.notes()},
            {r["Tech_ID"] for r in expected})

    def test_links_equal_the_graph_expansion(self):
        """Independent of requirement_groups: from the raw edges, every
        (dependent, prerequisite) member pair must be linked, and no
        other link may exist."""
        expected = set()
        for edge in self.graph["edges"]:
            for target in edge["target"]["members"]:
                for source in edge["source"]["members"]:
                    expected.add((target, source))

        found = set()
        for name, text in self.notes().items():
            tech_id = name.split(" ")[0]
            _, body = split_note(text)
            for link in LINK.findall(body):
                found.add((tech_id, link.split(" ")[0]))

        self.assertEqual(found, expected)

    def test_no_dangling_links_and_no_cluster_links(self):
        self.assert_no_dangling_links()
        for text in self.notes().values():
            self.assertNotRegex(" ".join(LINK.findall(text)), r"X\.\w\.\d+")

    def test_filenames_are_safe_and_unique(self):
        names = list(self.notes())
        self.assertEqual(len({n.lower() for n in names}), len(names))
        for name in names:
            self.assertFalse(set(name) & ob.FILENAME_REPLACED, name)
            self.assertLessEqual(len(name.encode("utf-8")), 200)

    def test_group_semantics_match_the_csv_cells(self):
        """Per technology: the number of requirement groups equals the
        non-empty DepGroup cells plus the groups inherited from a
        cluster gate; a cell with '|' is an 'any one' group."""
        by_id = {r["Tech_ID"]: r for r in self.rows}
        clusters = {}
        for row in self.rows:
            if row["Category"] == "CLUSTER":
                clusters[(row["Domain"], row["Tier"])] = [
                    c for c in (row[f"DepGroup{n}"].strip()
                                for n in range(1, 5)) if c]

        for name, text in self.notes().items():
            tech_id = name.split(" ")[0]
            row = by_id[tech_id]
            own = [row[f"DepGroup{n}"].strip() for n in range(1, 5)]
            own = [c for c in own if c]
            inherited = clusters.get((row["Domain"], row["Tier"]), [])
            headings = [h for h, _ in self.body_groups(tech_id)]
            self.assertEqual(len(headings), len(own) + len(inherited),
                             tech_id)
            for cell, heading in zip(own, headings):
                if "|" in cell and "any one" not in heading:
                    # A single-member cluster alternative is the only
                    # way a '|' cell can collapse to one link.
                    self.fail(f"{tech_id}: {cell!r} -> {heading}")

    @unittest.skipUnless(yaml, "PyYAML not installed")
    def test_every_note_has_valid_frontmatter(self):
        for text in self.notes().values():
            parsed = yaml.safe_load(split_note(text)[0])
            self.assertIn("tech_id", parsed)


# ── 15: settings and command line ───────────────────────────────────

class SettingsTest(Base):

    def load_with(self, **changes):
        with open(helpers.CONFIG, encoding="utf-8") as handle:
            text = handle.read()
        for key, value in changes.items():
            text = re.sub(rf'(?m)^{key}\s*=.*$',
                          lambda _m, k=key, v=value: f'{k} = {v}', text)
        directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, directory, ignore_errors=True)
        path = os.path.join(directory, "c.toml")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        with quiet():
            settings.load(path)

    def test_bad_folder_names_are_refused(self):
        for bad in ('""', '"."', '".."', '"a/b"', '"a\\\\b"', '" x"'):
            with self.assertRaises(SystemExit, msg=bad):
                self.load_with(entities_folder=bad)

    def test_same_folder_twice_is_refused_ignoring_case(self):
        with self.assertRaises(SystemExit):
            self.load_with(index_folder='"technologies"')

    def test_missing_keys_are_named(self):
        for key in ("obsidian_dir", "entities_folder", "index_folder"):
            with open(helpers.CONFIG, encoding="utf-8") as handle:
                text = re.sub(rf'(?m)^{key}\s*=.*$', "", handle.read())
            directory = tempfile.mkdtemp()
            self.addCleanup(shutil.rmtree, directory, ignore_errors=True)
            path = os.path.join(directory, "c.toml")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            with self.assertRaises(SystemExit) as caught, quiet():
                settings.load(path)
            self.assertIn(key, str(caught.exception))

    def test_custom_folder_names_are_used(self):
        self.load_with(entities_folder='"Notes"', index_folder='"Overview"')
        rows = [entity("A.1.01")]
        directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, directory, ignore_errors=True)
        loaded = data.load_data(write_csv(directory, rows))
        with quiet():
            ob.export_vault(loaded, data.build_graph(loaded),
                            os.path.join(directory, "v"))
        self.assertTrue(os.path.isdir(os.path.join(directory, "v", "Notes")))
        self.assertTrue(
            os.path.isdir(os.path.join(directory, "v", "Overview")))


class CliObsidianTest(Base):
    """Borrows the helpers of CliTest (not its tests)."""

    config = test_cli.CliTest.config
    run_cli = test_cli.CliTest.run_cli
    out = test_cli.CliTest.out

    def setUp(self):
        super().setUp()
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def vault(self):
        return self.out("obsidian")

    def count_notes(self):
        return len(os.listdir(os.path.join(self.vault(), "Technologies")))

    def test_default_run_writes_no_vault(self):
        code, _, _ = self.run_cli("--nosvg")
        self.assertEqual(code, 0)
        self.assertFalse(os.path.exists(self.vault()))

    def test_flag_writes_vault_and_reports_it(self):
        code, out, _ = self.run_cli("--obsidian", "--nosvg")
        self.assertEqual(code, 0)
        self.assertRegex(out, r"Obsidian: 24 notes and 5 index notes")
        self.assertEqual(self.count_notes(), 24)
        self.assertTrue(os.path.isfile(os.path.join(self.vault(), "README.md")))

    def test_check_never_writes_a_vault(self):
        code, _, _ = self.run_cli("--check", "--obsidian")
        self.assertEqual(code, 0)
        self.assertFalse(os.path.exists(self.vault()))
        self.assertFalse(os.path.exists(self.out()))

    def test_file_option_selects_the_input(self):
        path = write_csv(self.tmp, [entity("A.1.01"), entity("A.1.02")],
                         name="other.csv")
        code, out, _ = self.run_cli(
            "--obsidian", "--nosvg", "--file", path, csv=helpers.MINI)
        self.assertEqual(code, 0)
        self.assertEqual(self.count_notes(), 2)

    def test_only_the_vault_when_everything_else_is_skipped(self):
        code, _, _ = self.run_cli(
            "--obsidian", "--notxt", "--nodot", "--nosvg")
        self.assertEqual(code, 0)
        self.assertEqual(os.listdir(self.out()), ["obsidian"])

    def test_view_and_hide_options_do_not_change_the_vault(self):
        self.run_cli("--obsidian", "--nosvg")
        full = sorted(os.listdir(os.path.join(self.vault(), "Technologies")))
        shutil.rmtree(self.out())
        self.run_cli("--obsidian", "--nosvg", "--view", "domain",
                     "--filter", "Air", "--dim", "none",
                     "--hide-domain", "Land")
        self.assertEqual(
            sorted(os.listdir(os.path.join(self.vault(), "Technologies"))),
            full)

    def test_other_outputs_are_the_same_with_and_without_the_flag(self):
        self.run_cli("--nosvg")
        plain = {
            name: test_cli.read_bytes(self.out(*name.split("/")))
            for name in ("txt/tech_tree.txt", "dot/tech_tree_simple.dot",
                         "dot/tech_tree_grid.dot")}
        shutil.rmtree(self.out())
        self.run_cli("--nosvg", "--obsidian")
        for name, content in plain.items():
            self.assertEqual(
                test_cli.read_bytes(self.out(*name.split("/"))), content, name)


if __name__ == "__main__":
    unittest.main()
