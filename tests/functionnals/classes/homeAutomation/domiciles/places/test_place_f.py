"""extra import"""
import os
import tempfile
import unittest

"""core imports"""
from globalValues import ROOM_TYPE_BEDROOM
from globalValues import ROOM_TYPE_OFFICE
from classes.homeAutomation.domiciles.places.place import *

class Test_domicilePlace_f(unittest.TestCase):
    """
        functional testing class of the Place

            test scenarios:
                1. A bedroom becomes an office: it is still the same place
                2. A place is saved in a file, then loaded after a restart
                3. A place is cloned: it is another place
    """

    def test_functional_life_of_a_place(self):
        place = Place(placeName="chambre", placeType=ROOM_TYPE_BEDROOM, readOnly=False)
        uuid = place.uuid

        place.placeName = "bureau"
        place.placeType = ROOM_TYPE_OFFICE
        assert place.have_type(ROOM_TYPE_OFFICE) == True
        assert (place.placeId, place.placeName) == (uuid, "bureau")

    def test_functional_saved_place(self):
        place = Place(placeName="chambre d'été", placeType="grenier")

        with tempfile.TemporaryDirectory() as folder:
            filePath = os.path.join(folder, "place.json")

            with open(filePath, "w", encoding="utf-8") as file:
                file.write(place.to_json())
            with open(filePath, "r", encoding="utf-8") as file:
                loaded = Place.__init_from_json__(file.read())

        assert loaded == place
        assert loaded.uuid == place.uuid

    def test_functional_cloned_place(self):
        place = Place(placeName="chambre")
        clone = place.clone()

        assert clone.placeName == "chambre"
        assert clone.uuid != place.uuid
