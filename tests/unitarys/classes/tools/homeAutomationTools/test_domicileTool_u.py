"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.domiciles.places.exteriors.exterior import Exterior
from classes.homeAutomation.domiciles.places.rooms.room import Room
from classes.tools.homeAutomationTools.domicileTool import *
from tests.commons.commonClassTests_u import *

class Test_domicileTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the DomicileTool

            heritage:
                CommonClassTests_u

            test list:
                creation
                get value text
                get domicile class
                element of a domicile
                damaged element
                class of a mod
                compare domiciles
                compare places
    """

    coreClass = DomicileTool

    def setUp(self):
        self.instance = DomicileTool(id=1, readOnly=False)
        self.domicile = Domicile(domicileName="Maison", domicileStatus="occupied", domicilePlaces=[Room(placeName="Salon"), Exterior(placeName="Jardin")])

    def copy_domicile(self):
        """
            method used for get a copy of the domicile, which can be modified
        """
        return DomicileTool.build_domicile(DomicileTool.get_element(self.domicile))

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("domicileTool", "DomicileTool", True)

        with self.assertRaises(TypeError):
            DomicileTool(toolName=1)

    def test_get_value_text(self):
        assert [DomicileTool.get_value_text(value) for value in [None, "", "night", 2, 4.5]] == ["", "", "night", "2", "4.5"]

    def test_get_domicile_class(self):
        class Castle(Domicile):
            pass

        assert DomicileTool.get_domicile_class("Domicile") is Domicile
        assert DomicileTool.get_domicile_class("Castle") is Castle
        assert DomicileTool.get_domicile_class("Room") is DomicileTool.get_domicile_class(None) is None

    def test_element(self):
        element = DomicileTool.get_element(self.domicile)
        assert (element["uuid"], element["domicileClassesNames"]) == (self.domicile.domicileId, ["Domicile"])

        # the domicile was locked: its copy and the places of its copy can be modified
        domicile = DomicileTool.build_domicile(element)
        assert domicile.domicileId == self.domicile.domicileId
        assert domicile.readOnly == domicile.domicilePlaces[0].readOnly == False
        assert element["domicileData"]["readOnly"] == True

        domicile._domicileName = 1
        assert DomicileTool.get_element(domicile) is DomicileTool.get_element("not_a_domicile") is None

    def test_damaged_element(self):
        element = DomicileTool.get_element(self.domicile)

        for badValues in [{"domicileData": None}, {"domicileData": {}}, {"domicileClassesNames": ["Unknown"]}, {"domicileClassesNames": []}, {"uuid": "other"},
                          {"domicileData": {**element["domicileData"], "domicileName": 1}}]:
            assert DomicileTool.build_domicile({**element, **badValues}) is None, badValues

    def test_class_of_a_mod(self):
        class Farm(Domicile):
            def __init__(self, cowsCount: int = 0, **values):
                Domicile.__init__(self, **values)
                self.cowsCount = cowsCount

            def to_dict(self, excludeChecksum: bool = False):
                return {**Domicile.to_dict(self, excludeChecksum), "cowsCount": self.cowsCount}

        element = DomicileTool.get_element(Farm(cowsCount=12, domicileName="Ferme"))
        assert element["domicileClassesNames"] == ["Farm", "Domicile"]
        assert DomicileTool.build_domicile(element).cowsCount == 12

        # mod disabled: the domicile is loaded with its mother, its name changes and the values of the mod are kept
        element["domicileClassesNames"][0] = "DisabledFarm"
        domicile = DomicileTool.build_domicile(element)
        assert type(domicile) is Domicile
        domicile.domicileName = "Grande ferme"
        newElement = DomicileTool.get_element(domicile, element)
        assert newElement["domicileClassesNames"] == ["DisabledFarm", "Domicile"]
        assert (newElement["domicileData"]["cowsCount"], newElement["domicileData"]["domicileName"]) == (12, "Grande ferme")

        # without mod, the previous element changes nothing
        assert DomicileTool.get_element(self.domicile, DomicileTool.get_element(self.domicile)) == DomicileTool.get_element(self.domicile)

    def test_compare_domiciles(self):
        domicile = self.copy_domicile()
        assert DomicileTool.compare_domiciles(self.domicile, domicile) == []

        salon, jardin = domicile.domicilePlaces
        kitchen = Room(placeName="Cuisine")
        domicile.domicileStatus = "night"
        domicile.domicileLength = 12
        domicile.description = "valeur-secrete"
        domicile.tags = ["family"]
        assert domicile.remove_place(jardin.placeId) == domicile.add_place(kitchen) == True
        salon.roomFloor = 1

        assert DomicileTool.compare_domiciles(self.domicile, domicile) == [
            DomicileTool.get_change("dimensionsChanged", "domicileLength", None, 12.0),
            DomicileTool.get_change("statusChanged", "domicileStatus", "occupied", "night"),
            DomicileTool.get_change("updated", "description, tags"),
            DomicileTool.get_change("placeFloorChanged", "roomFloor", 0, 1, salon),
            DomicileTool.get_change("placeAdded", "domicilePlaces", None, "Cuisine", kitchen),
            DomicileTool.get_change("placeRemoved", "domicilePlaces", "Jardin", None, self.domicile.domicilePlaces[1])
        ]

    def test_compare_places(self):
        oldRoom = self.domicile.domicilePlaces[0]
        newRoom = self.copy_domicile().domicilePlaces[0]
        assert DomicileTool.compare_places(oldRoom, newRoom) == []
        newRoom.placeType = "bedroom"
        newRoom.extraData = {"token": "jeton-secret"}
        assert DomicileTool.compare_places(oldRoom, newRoom) == [
            {"operation": "placeTypeChanged", "attributeName": "placeType", "oldValue": "", "newValue": "bedroom", "place": newRoom},
            {"operation": "placeUpdated", "attributeName": "extraData", "oldValue": "", "newValue": "", "place": newRoom}
        ]