"""Settings pages must bind the same ViewHolder types that their factory creates."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
SETTINGS = ROOT / "TMessagesProj/src/main/java/tw/nekomimi/nekogram/settings"
BASE = SETTINGS / "BaseNekoSettingsActivity.java"
IMPORT_RE = re.compile(r"^import\s+(?!static\s)([\w.]+)\s*;\s*$", re.M)
CASE_RE = re.compile(r"case\s+(TYPE_\w+)\s*:(.*?)(?=case\s+TYPE_\w+\s*:|break\s*;)", re.S)
CTOR_RE = re.compile(r"new\s+([A-Za-z_][\w.]*)\s*\(")
CAST_RE = re.compile(r"\(\s*([A-Za-z_]\w*(?:\.[A-Za-z_]\w+)*)\s*\)\s*holder\s*\.\s*itemView")


def _imports(text):
    """Map simple class name -> fully qualified name for explicit non-static imports."""
    found = {}
    for match in IMPORT_RE.finditer(text):
        fqn = match.group(1)
        found.setdefault(fqn.rsplit(".", 1)[-1], fqn)
    return found


def _resolve(name, imports):
    return name if "." in name else imports.get(name)


def _factory_type_map(base_text):
    """Map every TYPE_* slot to the fully qualified class the factory instantiates."""
    imports = _imports(base_text)
    produced = {}
    for match in CASE_RE.finditer(base_text):
        slot, body = match.group(1), match.group(2)
        ctor = CTOR_RE.search(body)
        if ctor is None:
            continue
        resolved = _resolve(ctor.group(1), imports)
        if resolved:
            produced.setdefault(slot, resolved)
    return produced


def _consumed_types(text):
    """Fully qualified type of every cast applied to `holder.itemView`."""
    imports = _imports(text)
    resolved = set()
    for match in CAST_RE.finditer(text):
        fqn = _resolve(match.group(1), imports)
        if fqn:
            resolved.add(fqn)
    return resolved


def _settings_pages():
    return sorted(
        path
        for path in SETTINGS.glob("*.java")
        if path.name not in {"BaseNekoSettingsActivity.java", "BaseNekoXSettingsActivity.java"}
    )


class SettingsViewHolderContractTest(unittest.TestCase):
    def test_settings_pages_respect_factory_type_contract(self):
        """A page using the shared factory may only cast to types it really produces."""
        factory = _factory_type_map(BASE.read_text(encoding="utf-8"))
        produced = set(factory.values())
        self.assertTrue(produced, "shared factory exposes no cell types")
        for page in _settings_pages():
            text = page.read_text(encoding="utf-8")
            if "onCreateViewHolder" in text:
                continue  # page owns its own factory
            consumed = _consumed_types(text)
            if not consumed:
                continue
            unexpected = consumed - produced
            self.assertFalse(
                unexpected,
                "%s casts holder.itemView to %s, which the shared factory never "
                "produces (known: %s)"
                % (page.name, sorted(unexpected), sorted(produced)),
            )


if __name__ == "__main__":
    unittest.main()
