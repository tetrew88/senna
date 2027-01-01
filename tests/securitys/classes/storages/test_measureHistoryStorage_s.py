"""extra import"""
import os
import stat
import sys
import unittest

"""core imports"""
from classes.storages.measureHistoryStorage import *
from tests.commons.testHelpers.testStorages import *

class Test_measureHistoryStorage_s(StoragesTests, unittest.TestCase):
    """
        security testing class of the MeasureHistoryStorage

            heritage:
                StoragesTests

            test list:
                a name which looks like a request does not change the database
                only the user can read the file
                a file which is not a history is never changed
    """

    def setUp(self):
        StoragesTests.setUp(self)
        self.storage = MeasureHistoryStorage(storagePath=os.path.join(self.directory, "measures.db"), readOnly=False)
        self.addCleanup(self.storage.close)

    def test_security_request(self):
        assert self.storage.open() == True
        name = "'; DROP TABLE histories; --"
        element = {"uuid": name, "type": name, "unit": name, "sourceId": name, "sourceName": name, "placeId": name}
        assert self.storage.save_points([{"element": element, "points": {0: [1, 1, 1, 1]}}]) == True
        assert self.storage.read_elements() == [element]
        assert self.storage.read_points([name], 0, 300, 300) == {name: {0: [1, 1, 1, 1]}}
        assert self.storage.remove_histories(["' OR '1' = '1"]) == False
        assert self.storage.remove_histories([name]) == True

    @unittest.skipIf(sys.platform == "win32", "windows uses other permissions")
    def test_security_permissions(self):
        assert self.storage.open() == True
        assert stat.S_IMODE(os.stat(self.storage.storagePath).st_mode) == 0o600

    def test_security_other_file(self):
        content = b"important file of the user" * 50

        with open(self.storage.storagePath, "wb") as file:
            file.write(content)

        assert self.storage.open() == False

        with open(self.storage.storagePath, "rb") as file:
            assert file.read() == content
