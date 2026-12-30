"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.domiciles.places.exteriors.exterior import *

class Test_exterior_s(unittest.TestCase):
    """
        security testing class of the Exterior

            test list:
                a locked class does not change
                a falsified data does not create a exterior
                the identifier can not be chosen apart from the uuid
    """

    def setUp(self):
        self.exterior = Exterior(placeName="jardin", placeType="garden")

    def test_security_locked_class(self):
        checksum = self.exterior.checksum

        with self.assertRaises(PermissionError):
            self.exterior.placeType = "terrace"
        assert self.exterior.update({"placeType": "terrace"}) == False
        assert self.exterior.checksum == checksum

    def test_security_falsified_data(self):
        with self.assertRaises(TypeError):
            Exterior.__init_from_dict__({**self.exterior.to_dict(), "placeType": ["garden"]})

    def test_security_falsified_identifier(self):
        rebuilt = Exterior.__init_from_dict__({**self.exterior.to_dict(), "exteriorId": "false", "placeId": "false"})
        assert (rebuilt.exteriorId, rebuilt.placeId) == (self.exterior.uuid, self.exterior.uuid)
