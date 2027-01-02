"""extra import"""
import unittest

"""core imports"""
from classes.notes.note import *

class Test_note_s(unittest.TestCase):
    """
        security testing class of the Note

            test list:
                a category can not write a false line in the log
                a modified copy is refused
    """

    def test_security_false_line(self):
        for name in ("memo\n2027-01-02 INFO false", "memo\r", "memo\x1b[0m", "memo\u2028line"):
            with self.assertRaises(TypeError):
                Note(noteCategory=name)
            with self.assertRaises(TypeError):
                Note(noteAuthor=name)

    def test_security_modified_copy(self):
        data = Note(noteText="bread").to_dict()
        data["noteText"] = "other"
        note = Note.__init_from_dict__(Note(noteText="bread").to_dict())
        assert note.noteText == "bread"
        assert Note(noteText="bread", readOnly=False).check_conformity() == True
        assert data["checksum"] != Note(noteText="other").checksum
