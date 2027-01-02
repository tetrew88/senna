"""extra import"""
import unittest

"""core imports"""
from classes.storages.folderElementStorage import *
from tests.commons.testHelpers.testStorages import *

class Test_folderElementStorage_f(StoragesTests, unittest.TestCase):
    """
        functional testing class of the FolderElementStorage

            heritage:
                StoragesTests

            test list:
                elements found again after a restart
                an element written by hand
    """

    def setUp(self):
        StoragesTests.setUp(self)
        self.folder = os.path.join(self.directory, "elements")
        self.instance = FolderElementStorage(folderPath=self.folder, readOnly=False)

    def test_functional_restart(self):
        assert self.instance.save_element({"uuid": "a", "name": "Maison"}) == True
        assert FolderElementStorage(folderPath=self.folder).read_element("a") == {"uuid": "a", "name": "Maison"}

    def test_functional_written_by_hand(self):
        assert self.instance.save_element({"uuid": "a", "name": "Maison"}) == True
        os.rename(os.path.join(self.folder, "a.json"), os.path.join(self.folder, "b.json"))
        assert self.instance.read_elements() == [{"uuid": "b", "name": "Maison"}]
