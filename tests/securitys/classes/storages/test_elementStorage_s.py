"""extra import"""
import unittest

"""core imports"""
from classes.storages.elementStorage import *


class Test_elementStorage_s(unittest.TestCase):
    """
        security testing class of the ElementStorage

            test list:
                elements never exported with the storage
    """

    def test_security_elements_never_exported(self):
        storage = ElementStorage()
        assert storage.save_element({"uuid": "a", "secret": "valeur-secrete"}) == True

        for exported in [str(storage), storage.to_json()]:
            assert "valeur-secrete" not in exported