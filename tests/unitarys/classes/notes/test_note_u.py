"""extra import"""
import unittest

"""core imports"""
from classes.notes.note import *
from tests.commons.commonClassTests_u import *

class Test_note_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Note

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                state
                update and from_dict
    """

    coreClass = Note
    def setUp(self):
        self.instance = Note(noteText="bread", noteCategory="shopping", noteAuthor="tetrew", noteDate="2027-01-02", id=1, readOnly=False)

    def test_creation(self):
        note = Note()
        assert (note.noteText, note.noteCategory, note.noteState, note.noteAuthor, note.noteDate) == ("", "memo", "toDo", "", "")
        assert (note.isConform, self.instance.isConform, "noteText: bread" in str(self.instance)) == (True, True, True)
        assert Note.get_hidden_attributes_names() == ["noteText", "noteAuthor"]

    def test_attributes(self):
        values = {
            "noteText": (["new", "", "two\nlines", "x" * 300], [1, None, "x" * 301]),
            "noteCategory": (["shopping", "my list", "x" * 50], ["", 1, None, "x" * 51, "two\nlines", " space"]),
            "noteState": (["toDo", "done"], ["", "other", None, 1]),
            "noteAuthor": (["lea", ""], [1, None, "x" * 51, "two\nlines"]),
            "noteDate": (["2028-02-29", ""], ["2027-02-29", "02/01/2027", None, 1])
        }

        for name, (goodValues, badValues) in values.items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(Note(**{name: value}), name) == value

            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                with self.assertRaises(TypeError):
                    Note(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(Note(), name, goodValues[0])

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", 1)
            assert (self.instance.isConform, self.instance.to_dict()) == (False, {})
            setattr(self.instance, f"_{name}", backup)

        assert self.instance.isConform == True

    def test_state(self):
        assert (self.instance.is_done(), self.instance.set_done(), self.instance.is_done()) == (False, True, True)
        assert (self.instance.set_done(False), self.instance.noteState) == (True, "toDo")
        assert (self.instance.set_done(1), self.instance.set_done(None), Note().set_done()) == (False, False, False)

    def test_update_and_from_dict(self):
        assert self.instance.update({"noteText": "milk", "noteState": "done"}) == True
        data = self.instance.to_dict()
        note = Note(readOnly=False)
        assert (note.from_dict(data), note.noteText, note.noteState, note.noteDate) == (True, "milk", "done", "2027-01-02")
        # a bad data: the class takes back its values
        assert (note.from_dict({**data, "noteDate": "tomorrow"}), note.from_dict(1), note.noteText) == (False, False, "milk")
        assert (Note().update({"noteText": "x"}), self.instance.update(1)) == (False, False)
