"""extra import"""
import unittest

"""core imports"""
from classes.storages.folderElementStorage import *
from tests.commons.testHelpers.testStorages import *

class Test_folderElementStorage_s(StoragesTests, unittest.TestCase):
    """
        security testing class of the FolderElementStorage

            heritage:
                StoragesTests

            test list:
                an element never leaves the folder
    """

    def setUp(self):
        StoragesTests.setUp(self)
        self.folder = os.path.join(self.directory, "elements")
        self.instance = FolderElementStorage(folderPath=self.folder, readOnly=False)

    def test_security_path(self):
        secretPath = os.path.join(self.directory, "secret.json")
        with open(secretPath, "w", encoding="utf-8") as file:
            file.write('{"name": "secret"}')

        for uuid in ("../secret", "..\\secret", secretPath[:-5]):
            assert self.instance.save_element({"uuid": uuid, "name": "changed"}) == self.instance.remove_element(uuid) == False
            assert self.instance.read_element(uuid) is None

        with open(secretPath, encoding="utf-8") as file:
            assert file.read() == '{"name": "secret"}'
