"""extra import"""
import unittest

"""core imports"""
from classes.notes.noteManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testSharedElements import *

class Test_noteManager_u(SharedElementsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NoteManager

            heritage:
                SharedElementsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                write
                change
                remove
    """

    coreClass = NoteManager
    managerClass = NoteManager
    def setUp(self):
        SharedElementsTests.setUp(self)
        self.instance = self.manager

    def test_creation(self):
        assert (self.instance.managerName, self.instance.isConform, self.instance.get_notes()) == ("notes", True, [])
        assert (self.instance.get_element_class(), self.instance.get_max_elements_count()) == (Note, MAX_NOTES)

    def test_write(self):
        assert self.instance.write_note("bread", "shopping", "tetrew") == self.instance.write_note("call lea", noteDate="2027-01-05") == True
        assert self.get_events_names() == ["NoteRegistered", "NoteRegistered"]
        assert [note.noteText for note in self.instance.get_notes()] == ["bread", "call lea"]
        assert ([note.noteText for note in self.instance.get_notes("shopping")], self.instance.get_notes("other")) == (["bread"], [])
        assert [note.noteText for note in self.instance.get_notes(noteDate="2027-01-05")] == ["call lea"]
        note = self.instance.get_notes("shopping")[0]
        assert (self.instance.get_note(note.uuid).noteAuthor, self.instance.get_note("unknown")) == ("tetrew", None)

        for values in (("",), ("  ",), (1,), ("x" * 301,), ("x", ""), ("x", "memo", 1), ("x", "memo", "", "tomorrow")):
            assert self.instance.write_note(*values) == False
            assert self.get_events_names() == ["FailedRegisterNote"]

    def test_change(self):
        assert self.instance.write_note("bread", "shopping") == True
        noteUuid = self.instance.get_notes()[0].uuid
        self.receivedEvents.clear()
        assert (self.instance.set_note_done(noteUuid), self.instance.get_note(noteUuid).is_done(), self.instance.get_notes_to_do()) == (True, True, [])
        assert (self.instance.set_note_done(noteUuid, False), len(self.instance.get_notes_to_do("shopping"))) == (True, 1)
        assert (self.instance.change_note_text(noteUuid, "milk"), self.instance.get_note(noteUuid).noteText) == (True, "milk")
        assert self.get_events_names() == ["NoteCompleted", "NoteReopened", "NoteUpdated"]
        assert (self.instance.change_note_text(noteUuid, ""), self.instance.change_note_text(noteUuid, 1), self.instance.set_note_done(noteUuid, 1)) == (False, False, False)
        assert (self.instance.change_note_text("unknown", "x"), self.instance.get_note(noteUuid).noteText) == (False, "milk")
        assert self.get_events_names() == ["FailedUpdateNote", "FailedUpdateNote", "FailedChangeNoteState", "NoteNotFound"]

    def test_remove(self):
        for text in ("bread", "milk", "salt"):
            assert self.instance.write_note(text, "shopping") == True

        notes = self.instance.get_notes()
        assert self.instance.set_note_done(notes[0].uuid) == self.instance.set_note_done(notes[1].uuid) == True
        assert (self.instance.remove_done_notes("memo"), self.instance.remove_done_notes("shopping"), self.instance.remove_done_notes()) == (0, 2, 0)
        assert (self.instance.remove_note(notes[2].uuid), self.instance.remove_note(notes[2].uuid), self.instance.get_notes()) == (True, False, [])
        assert self.get_events_names()[-4:] == ["NoteUnregistered", "NoteUnregistered", "NoteUnregistered", "NoteNotFound"]
