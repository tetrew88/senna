"""extra import"""
import unittest

"""core imports"""
from classes.notes.note import Note
from classes.storages.sharedElementManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_sharedElementManager_s(SharedElementsTests, unittest.TestCase):
    """
        security testing class of the SharedElementManager

            heritage:
                SharedElementsTests

            test list:
                a damaged record hides only itself
                an element never takes the uuid of another one
    """

    def test_security_damaged_record(self):
        assert self.manager.write_note("bread") == True
        assert self.manager._elementStorage.save_element({"uuid": "damaged", "elementClassesNames": ["os"], "elementData": {}}) == True
        assert [note.noteText for note in self.manager.get_elements()] == ["bread"]
        # it is not erased by the next writing
        assert (self.manager.write_note("milk"), len(self.manager._elementStorage.read_elements())) == (True, 3)

    def test_security_uuid(self):
        assert self.manager.write_note("bread") == self.manager.write_note("milk") == True
        first, second = self.manager.get_elements()

        def change_uuid(element):
            element._uuid = second.uuid

            return True

        assert self.manager.change_element(first.uuid, change_uuid) is None
        assert [note.uuid for note in self.manager.get_elements()] == [first.uuid, second.uuid]
