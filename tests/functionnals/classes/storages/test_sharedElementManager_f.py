"""extra import"""
import unittest
import threading

"""core imports"""
from classes.storages.sharedElementManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_sharedElementManager_f(SharedElementsTests, unittest.TestCase):
    """
        functional testing class of the SharedElementManager

            heritage:
                SharedElementsTests

            test list:
                changes made at the same time by several programs are all kept
    """

    def test_functional_same_time(self):
        managers = [self.manager, self.create_shared_manager()]

        def write(manager, name):
            for index in range(5):
                assert manager.write_note(f"{name} {index}") == True

        threads = [threading.Thread(target=write, args=(manager, index)) for index, manager in enumerate(managers)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        assert len(self.manager.get_elements()) == 10
