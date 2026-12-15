# SPDX-License-Identifier: GPL-3.0-or-later
"""Static checks over the SailfishOS port: the Qt 5.6 traps the host's
qmllint lets through, names that must agree across the packaging files,
and the reviewer's map. They read the sources; nothing is built.

Run with: python3 -m pytest -q tests/"""

import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SPEC = next(ROOT.glob("rpm/*.spec"))
NAME = SPEC.stem
QML = sorted(ROOT.glob("qml/**/*.qml"))
JS = sorted(ROOT.glob("qml/**/*.js"))
TS = ROOT / "translations" / (NAME + ".ts")


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def code(path):
    """A file's text without its // comments (a :// in a URL is kept)."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        cut = re.search(r"(?<!:)//", line)
        out.append(line[:cut.start()] if cut else line)
    return "\n".join(out)


def spec_field(field):
    m = re.search(r"^%s:\s*(\S+)" % field, SPEC.read_text(encoding="utf-8"), re.M)
    assert m, field
    return m.group(1)


# --- Qt 5.6 (SailfishOS) traps ---

def test_qmllint():
    """qmllint parses every QML file. Planted-bug: an unbalanced brace."""
    lint = shutil.which("qmllint-qt5") or shutil.which("qmllint")
    if not lint:
        pytest.skip("no qmllint")
    r = subprocess.run([lint] + [str(p) for p in QML], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


ES5_TRAPS = [
    (r"=>", "arrow function"),
    (r"\?\.", "optional chaining"),
    (r"\?\?", "nullish coalescing"),
    (r"`", "template literal"),
    (r"\blet\s", "let"),
    (r"\bconst\s", "const"),
]


@pytest.mark.parametrize("pattern,what", ES5_TRAPS)
def test_qml_javascript_is_es5(pattern, what):
    """Qt 5.6's V4 engine is ES5: newer syntax is a parse error on the
    phone that a newer qmllint accepts. Planted-bug: one arrow function."""
    hits = ["%s:%d" % (p.name, i) for p in QML + JS
            for i, line in enumerate(code(p).splitlines(), 1) if re.search(pattern, line)]
    assert not hits, what


def test_no_default_property_list():
    """Qt 5.6 cannot parse `default property list<T>`."""
    assert not [p.name for p in QML if re.search(r"default\s+property\s+list<", code(p))]


def test_no_function_style_connections():
    """`function onX()` in Connections is Qt 5.15+; Qt 5.6 needs `onX:`."""
    assert not [p.name for p in QML if re.search(r"\bfunction\s+on[A-Z]\w*\s*\(", code(p))]


def test_no_private_silica():
    """Private Silica API changes without notice and the store refuses it."""
    assert not [p.name for p in QML if "Sailfish.Silica.private" in p.read_text(encoding="utf-8")]


def test_imports_are_versioned():
    """Qt 5.6 needs a version on every module import."""
    bad = []
    for p in QML:
        for line in code(p).splitlines():
            m = re.match(r"\s*import\s+([A-Za-z][\w.]*)\s*$", line)
            if m:
                bad.append("%s: %s" % (p.name, m.group(1)))
    assert not bad


# --- translations ---

def qstrids(path):
    return re.findall(r'qsTrId\("([^"]+)"', path.read_text(encoding="utf-8"))


def test_every_qstrid_has_its_text_directly_above():
    """sailfishapp_i18n_idbased takes the English text from the //% line
    right above a qsTrId; without it the id itself shows. Planted-bug:
    a blank line between a //% and its qsTrId."""
    missing = []
    for p in QML:
        lines = p.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            for tid in re.findall(r'qsTrId\("([^"]+)"', line):
                above = lines[max(0, i - 3):i][::-1]
                ok = False
                for back in above:
                    if not back.strip():
                        break
                    if back.strip().startswith("//%"):
                        ok = True
                        break
                if not ok:
                    missing.append("%s:%d %s" % (p.name, i + 1, tid))
    assert not missing


def test_translation_file_is_in_step():
    """The .ts is what a translator starts from. Planted-bug: a new
    qsTrId without running lupdate."""
    used = {t for p in QML for t in qstrids(p)}
    if not TS.exists():
        assert not used, "qsTrId without a translations/%s.ts" % NAME
        return
    ts = TS.read_text(encoding="utf-8")
    assert used == set(re.findall(r'<message id="([^"]+)"', ts))
    for loc in re.findall(r'<location filename="\.\./([^"]+)"', ts):
        assert (ROOT / loc).exists(), loc


# --- licence ---

def test_every_source_file_has_a_licence_header():
    """The GPL header block (or an SPDX line) in the first lines.
    Planted-bug: a new file without one."""
    missing = []
    for p in QML + JS + sorted(ROOT.glob("tests/*.py")):
        head = "".join(p.read_text(encoding="utf-8").splitlines(True)[:12])
        if "GNU General Public License" not in head and "SPDX-License-Identifier" not in head:
            missing.append(p.relative_to(ROOT).as_posix())
    assert not missing


def test_licence_agrees_with_the_spec():
    """The spec says GPLv3+, the headers say "or any later version", and
    LICENSE holds the full text."""
    assert spec_field("License") == "GPLv3+"
    for p in QML + JS:
        head = "".join(p.read_text(encoding="utf-8").splitlines(True)[:12])
        if "GNU General Public License" in head:
            assert "either version 3 of the License, or" in head, p.name
    lic = read("LICENSE")
    assert "GNU GENERAL PUBLIC LICENSE" in lic and "Version 3" in lic
    assert len(lic.splitlines()) > 600


# --- packaging ---

def test_desktop_file_and_sandbox():
    """Exec, Icon and the sandbox names agree with the package name.
    Planted-bug: rename ApplicationName."""
    d = read(NAME + ".desktop")
    assert re.search(r"^Exec=sailfish-qml %s$" % re.escape(NAME), d, re.M)
    assert re.search(r"^Icon=%s$" % re.escape(NAME), d, re.M)
    assert "[X-Sailjail]" in d
    sj = d[d.index("[X-Sailjail]"):]
    assert re.search(r"^OrganizationName=net\.mowerk$", sj, re.M)
    assert re.search(r"^ApplicationName=%s$" % re.escape(NAME), sj, re.M)
    assert re.search(r"^Permissions=", sj, re.M)


def test_packaging_names_agree():
    """The spec, the .pro, the main QML file and the icons carry one name."""
    assert spec_field("Name") == NAME
    assert re.search(r"^TARGET\s*=\s*%s$" % re.escape(NAME), read(NAME + ".pro"), re.M)
    assert (ROOT / "qml" / (NAME + ".qml")).exists()
    for size in ("86x86", "108x108", "128x128", "172x172"):
        assert (ROOT / "icons" / size / (NAME + ".png")).exists(), size


def test_readme_installs_the_spec_version():
    """The app shows no version; the README's install line is the one
    place a user reads it. Planted-bug: bump the spec only."""
    lines = re.findall(r"install-local %s-([\d.]+)-\d+\.noarch\.rpm" % re.escape(NAME), read("README.md"))
    # the first one, in the SailfishOS section, is the current one;
    # later ones belong to older release notes
    assert lines and lines[0] == spec_field("Version"), lines


# --- the reviewer's map ---

def test_every_qml_file_is_in_the_review_hints():
    """review-and-architecture-hints.md is the map a reviewer reads first.
    Planted-bug: add a page without naming it there."""
    hints = read("review-and-architecture-hints.md")
    assert not [p.name for p in QML if p.name not in hints]
