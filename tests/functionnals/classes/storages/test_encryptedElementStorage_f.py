"""extra import"""
import threading
import unittest

"""core imports"""
from classes.storages.encryptedElementStorage import *
from tests.commons.testHelpers.testStorages import *


class Test_encryptedElementStorage_f(StoragesTests, unittest.TestCase):
    """
        functional testing class of the EncryptedElementStorage

            heritage:
                StoragesTests

            test list:
                elements found again after a restart
                two programs change the same element
    """

    def test_scenario_restart(self):
        assert self.create_storage().save_element({"uuid": "a", "name": "Maison"}) == True
        assert self.create_storage().read_element("a") == {"uuid": "a", "name": "Maison"}

    def test_scenario_two_programs(self):
        assert self.create_storage().save_element({"uuid": "a", "count": 0}) == True
        results = []

        def count(storage):
            for index in range(10):
                results.append(storage.change_element("a", lambda element: {**element, "count": element["count"] + 1}))

        threads = [threading.Thread(target=count, args=(self.create_storage(),)) for index in range(2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        # no change is lost
        assert results == [True] * 20
        assert self.create_storage().read_element("a")["count"] == 20