"""extra import"""
import unittest

"""core imports"""
from classes.notes.noteManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_noteManager_f(SharedElementsTests, unittest.TestCase):
    """
        functional testing class of the NoteManager

            heritage:
                SharedElementsTests

            test list:
                two programs see the same notes
    """

    def test_functional_two_programs(self):
        other = self.create_shared_manager()
        assert self.manager.write_note("bread", "shopping") == other.write_note("milk", "shopping") == True
        note = self.manager.get_notes("shopping")[1]
        assert (note.noteText, self.manager.set_note_done(note.uuid), other.get_note(note.uuid).is_done()) == ("milk", True, True)
        assert (other.remove_done_notes("shopping"), len(self.manager.get_notes())) == (1, 1)
