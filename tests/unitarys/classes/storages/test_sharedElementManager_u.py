"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.notes.note import Note
from classes.storages.sharedElementManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testSharedElements import *

class Test_sharedElementManager_u(SharedElementsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SharedElementManager

            heritage:
                SharedElementsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                elements
                refused adding
                one reading
                expired elements
                records
    """

    coreClass = SharedElementManager
    def setUp(self):
        SharedElementsTests.setUp(self)
        self.instance = SharedElementManager(managerName="tests", logFilePath=os.path.join(self.directory, "tests.log"), readOnly=False)
        self.instance.on_event = self.receivedEvents.append

    def test_creation(self):
        assert (self.instance.get_element_class(), self.instance.get_max_elements_count(), self.instance.check_element_before_adding(MainClass())) == (MainClass, 0, True)
        assert (self.instance.get_elements(), self.instance.add_element(MainClass()), self.instance.change_element("unknown", None)) == ([], False, None)
        # the mother has no event for its elements
        assert (self.instance.emit_element_event("registered"), self.receivedEvents) == (False, [])

    def test_elements(self):
        assert self.instance.open_encrypted_storage(os.path.join(self.directory, "elements.sen")) == True
        element = MainClass(description="first")
        assert (self.instance.add_element(element), self.instance.add_element(element), self.instance.add_element(1)) == (True, False, False)
        # an element locked before its adding can still be changed
        assert self.instance.update_element(element.uuid, {"description": "changed"}) == True
        assert (self.instance.get_element(element.uuid).description, self.instance.get_element("unknown")) == ("changed", None)
        assert (self.instance.remove_element(element.uuid), self.instance.get_elements()) == (True, [])

    def test_refused_adding(self):
        note = Note(noteText="bread")
        assert self.manager.add_element(note) == True

        for element, reason in ((1, SHARED_ELEMENT_NOT_CONFORM), (MainClass(), SHARED_ELEMENT_NOT_CONFORM), (Note(), SHARED_ELEMENT_NOT_CONFORM), (note, SHARED_ELEMENT_NOT_CONFORM)):
            assert self.manager.add_element(element) == False
            assert (type(self.receivedEvents[-1]).__name__, self.receivedEvents[-1].subEvent) == ("FailedRegisterNote", reason)

        with mock.patch.object(NoteManager, "get_max_elements_count", return_value=1):
            assert (self.manager.add_element(Note(noteText="milk")), self.receivedEvents[-1].subEvent) == (False, SHARED_ELEMENT_TOO_MANY)
        with mock.patch.object(EncryptedElementStorage, "write_data", return_value=False):
            assert (self.manager.add_element(Note(noteText="milk")), self.receivedEvents[-1].subEvent) == (False, SHARED_ELEMENT_NOT_SAVED)
            assert (self.manager.update_element(note.uuid, {"noteText": "milk"}), self.receivedEvents[-1].subEvent) == (False, SHARED_ELEMENT_NOT_CHANGED)
            assert (self.manager.remove_element(note.uuid), type(self.receivedEvents[-1]).__name__) == (False, "FailedUnregisterNote")
        closedManager = NoteManager(readOnly=False)
        closedManager.on_event = self.receivedEvents.append
        assert (closedManager.add_element(Note(noteText="milk")), self.receivedEvents[-1].subEvent) == (False, SHARED_ELEMENT_STORAGE_NOT_READY)

    def test_one_reading(self):
        assert self.manager.write_note("bread") == True
        with mock.patch.object(EncryptedElementStorage, "read_elements", autospec=True, side_effect=EncryptedElementStorage.read_elements) as reading:
            for index in range(3):
                # a change of the given note stays outside of the manager
                self.manager.get_elements()[0].noteText = "other"

            assert (self.manager.get_elements()[0].noteText, reading.call_count) == ("bread", 1)

    def test_expired(self):
        assert self.manager.write_note("short", timeToLive=1) == True
        with mock.patch.object(Note, "isExpired", new_callable=mock.PropertyMock, return_value=True):
            assert self.manager.get_elements() == []
            # the expired element leaves its place
            assert self.manager.write_note("new") == True
        assert [note.noteText for note in self.manager.get_elements()] == ["new"]

    def test_records(self):
        class ModNote(Note):
            pass

        note = ModNote(noteText="bread", readOnly=False)
        record = self.manager.get_element_record(note)
        assert (record["elementClassesNames"], type(self.manager.build_element(record))) == (["ModNote", "Note"], ModNote)
        # class of the mod of another program: shown as a Note, and nothing is lost when it is saved again
        record["elementClassesNames"][0] = "UnknownNote"
        record["elementData"]["modColor"] = "red"
        builtNote = self.manager.build_element(record)
        newRecord = self.manager.get_element_record(builtNote, record)
        assert (type(builtNote), newRecord["elementClassesNames"], newRecord["elementData"]["modColor"]) == (Note, ["UnknownNote", "Note"], "red")

        for badRecord in (None, {}, {**record, "uuid": "other"}, {**record, "elementClassesNames": ["Unknown"]}, {**record, "elementData": {"noteText": 1}}):
            assert (self.manager.build_element(badRecord), self.manager.is_record_expired(badRecord)) == (None, False)
        assert (self.manager.get_element_record(builtNote, {}), self.manager.get_element_record(1)) == (None, None)
