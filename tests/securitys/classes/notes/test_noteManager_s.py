"""extra import"""
import unittest

"""core imports"""
from classes.notes.noteManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_noteManager_s(SharedElementsTests, unittest.TestCase):
    """
        security testing class of the NoteManager

            heritage:
                SharedElementsTests

            test list:
                the text and the author are never in the log, in the events or readable in the file
                a locked manager changes nothing
    """

    def test_security_private_text(self):
        assert self.manager.write_note("secret-text", "memo", "secret-author") == True
        noteUuid = self.manager.get_notes()[0].uuid
        assert self.manager.set_note_done(noteUuid) == self.manager.change_note_text(noteUuid, "secret-other") == self.manager.remove_note(noteUuid) == True
        assert self.manager.write_note("secret-last") == True

        for event in self.receivedEvents:
            assert "secret" not in str(event.to_dict())

        for name in (NOTES_FILE_NAME, NOTES_LOG_FILE_NAME):
            with open(os.path.join(self.directory, "elements", name), "rb") as file:
                assert b"secret" not in file.read()

    def test_security_locked_manager(self):
        assert self.manager.write_note("bread") == True
        note = self.manager.get_notes()[0]
        self.manager.lock()
        assert (self.manager.write_note("milk"), self.manager.set_note_done(note.uuid), self.manager.remove_note(note.uuid), self.manager.remove_done_notes()) == (False, False, False, 0)
        assert [note.noteText for note in self.manager.get_notes()] == ["bread"]
