"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.domiciles.domicile import *

class Test_domicile_s(unittest.TestCase):
    """
        security testing class of the Domicile

            test list:
                a data can not choose a class which is not a place
                a name can not write a false line in a log
                a locked domicile does not change, its places neither
                a falsified data does not change the domicile
                two places can not have the same uuid
    """

    def setUp(self):
        self.kitchen = Room(placeName="cuisine", readOnly=False)
        self.domicile = Domicile(domicileName="maison", domicilePlaces=[self.kitchen], readOnly=False)

    def test_security_class_chosen_by_the_data(self):
        data = self.domicile.to_dict()

        # the name of a class which is not a daughter of Place is never used
        for name in ("Domicile", "MainClass", "ProcessTool", "os.system", "__import__"):
            data["domicilePlaces"][0]["placeClassesNames"] = [name, "Room", "Place"]
            assert type(Domicile.__init_from_dict__(data).domicilePlaces[0]) is Room

            data["domicilePlaces"][0]["placeClassesNames"] = [name]
            with self.assertRaises(ValueError):
                Domicile.__init_from_dict__(data)

    def test_security_name_on_several_lines(self):
        for name in ("domicile\nERROR false line", "domicile\r", "domicile\x1b[31m", "domicile\x00", "a" * 1000000):
            with self.assertRaises(TypeError):
                self.domicile.domicileName = name
        assert self.domicile.domicileName == "maison"

    def test_security_locked_domicile(self):
        self.domicile.lock()
        checksum = self.domicile.checksum

        self.domicile.get_place(self.kitchen.uuid).placeName = "salon"
        self.domicile.domicilePlaces[0].placeName = "salon"
        self.domicile.get_places_by_name("cuisine")[0].placeName = "salon"
        self.domicile.domicilePlaces.clear()
        assert self.domicile.add_place(Room()) == False
        assert self.domicile.remove_place(self.kitchen.uuid) == False
        assert self.domicile.checksum == checksum

    def test_security_falsified_data(self):
        data = self.domicile.to_dict()
        checksum = self.domicile.checksum

        for places in (None, "places", {}, [None], [{"placeClassesNames": ["Room", "Place"], "placeData": "bad"}], [{"placeClassesNames": ["Room", "Place"], "placeData": {**self.kitchen.to_dict(), "placeName": 1}}]):
            assert self.domicile.from_dict({**data, "domicileName": "falsified", "domicilePlaces": places}) == False
            assert self.domicile.checksum == checksum

    def test_security_same_uuid(self):
        data = self.domicile.to_dict()
        data["domicilePlaces"] = data["domicilePlaces"] * 2

        with self.assertRaises(TypeError):
            Domicile.__init_from_dict__(data)
