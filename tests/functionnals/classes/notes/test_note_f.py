"""extra import"""
import unittest

"""core imports"""
from classes.notes.note import *

class Test_note_f(unittest.TestCase):
    """
        functional testing class of the Note

            test list:
                a note copied in json keeps its informations
    """

    def test_functional_json(self):
        note = Note(noteText="two\nlines é", noteCategory="my list", noteAuthor="lea", readOnly=False)
        assert note.set_done() == True
        copiedNote = Note.__init_from_json__(note.to_json())
        assert (copiedNote.noteText, copiedNote.noteCategory, copiedNote.is_done(), copiedNote.uuid) == ("two\nlines é", "my list", True, note.uuid)
