"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.shortcut import *
from tests.commons.commonClassTests_u import *

class Test_shortcut_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Shortcut

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                is_same
                icon
                update
                from_dict
    """

    coreClass = Shortcut

    def setUp(self):
        self.instance = Shortcut(shortcutTitle="Musique", shortcutKind="application", shortcutTarget="music", shortcutOwner="tetrew", shortcutIcon="M", shortcutColor="#112233", shortcutPosition=2, id=1, readOnly=False)

    def test_creation(self):
        assert (Shortcut().isConform, self.instance.isConform) == (True, True)
        assert Shortcut.get_hidden_attributes_names() == ["shortcutTarget"]
        assert "shortcutTitle: Musique" in str(self.instance)
        self.instance._shortcutKind = "bad"
        assert (str(self.instance), self.instance.to_dict()) == (NOT_CONFORM_TEXT, {})

    def test_attributes(self):
        values = {
            "shortcutTitle": (["new", "x" * 100], [1, None, "x" * 101, "two\nlines"]),
            "shortcutKind": (["page", "application", "scenario", "action"], ["", "other", None, 1]),
            "shortcutTarget": (["new"], [1, None, "x" * 101, "two\nlines"]),
            "shortcutOwner": (["new", ""], [1, None, "two\nlines"]),
            "shortcutIcon": (["new", ""], [1, None]),
            "shortcutColor": (["#aabbcc", "good"], [1, None]),
            "shortcutPosition": ([0, 50], [-1, True, 1.5, "1", None])
        }

        for name, (goodValues, badValues) in values.items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(Shortcut(**{name: value}), name) == value

            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                with self.assertRaises(TypeError):
                    Shortcut(**{name: value})

        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.shortcutTitle = "b"

    def test_is_same(self):
        other = Shortcut(shortcutTitle="other title", shortcutKind="application", shortcutTarget="music", shortcutOwner="tetrew", readOnly=False)
        assert self.instance.is_same(other) == True
        for name, value in [("shortcutOwner", "lea"), ("shortcutTarget", "radio"), ("shortcutKind", "page")]:
            changed = Shortcut.__init_from_dict__(other.to_dict())
            changed.unlock()
            setattr(changed, name, value)
            assert self.instance.is_same(changed) == False
        assert self.instance.is_same("music") == False

    def test_icon(self):
        assert self.instance.get_icon() == "M"
        # without icon: never an empty button
        for kind in ["page", "application", "scenario", "action"]:
            assert Shortcut(shortcutTitle="musique", shortcutKind=kind).get_icon() != ""

    def test_update(self):
        assert self.instance.update({"shortcutTitle": "Radio", "description": "new", "unknown": 1}) == True
        assert (self.instance.shortcutTitle, self.instance.description) == ("Radio", "new")
        assert self.instance.update({"unknown": 1}) == self.instance.update("bad") == False
        self.instance.lock()
        assert self.instance.update({"shortcutTitle": "a"}) == False

    def test_from_dict(self):
        other = Shortcut(readOnly=False)
        content = str(other)
        for data in [{}, None, self.instance.to_dict() | {"shortcutKind": "bad"}, self.instance.to_dict() | {"priority": 50}]:
            assert other.from_dict(data) == False
            assert str(other) == content
        assert other.from_dict(self.instance.to_dict()) == True
        assert other == self.instance
