"""extra import"""
import threading
import unittest

"""core imports"""
from classes.storages.elementStorage import *


class Test_elementStorage_f(unittest.TestCase):
    """
        functional testing class of the ElementStorage

            test list:
                several threads change the same element
    """

    def test_scenario_several_threads(self):
        storage = ElementStorage()
        assert storage.save_element({"uuid": "a", "count": 0}) == True

        def count():
            for index in range(50):
                storage.change_element("a", lambda element: {**element, "count": element["count"] + 1})

        threads = [threading.Thread(target=count) for index in range(4)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        assert storage.read_element("a")["count"] == 200