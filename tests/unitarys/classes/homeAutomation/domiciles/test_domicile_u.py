"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from globalValues import DOMICILE_STATUSES
from classes.homeAutomation.domiciles.domicile import *
from tests.commons.commonClassTests_u import *

class DomicileTestRoom(Room):
    """
        place of a mod, used by the tests
    """


class DomicileTestSmallRoom(DomicileTestRoom):
    """
        daughter of the place of a mod, used by the tests
    """


class Test_domicile_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Domicile

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                floors and status
                rooms and exteriors
                files
                dimensions
                domicileId
                places of a locked domicile
                check methods
                have and get methods
                add_place
                remove_place
                restore methods
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = Domicile

    def setUp(self):
        self.kitchen = Room(placeName="Cuisine", placeType="kitchen", readOnly=False)
        self.bedroom = Room(placeName="chambre", placeType="bedroom", roomFloor=1, readOnly=False)
        self.cellar = DomicileTestRoom(placeName="cave", roomFloor=-1, readOnly=False)
        self.garden = Exterior(placeName="jardin", placeType="garden", readOnly=False)
        self.instance = Domicile(domicileName="maison", domicilePlaces=[self.kitchen, self.bedroom, self.cellar], domicileFloorsCount=2, domicileStatus="occupied", domicileLength=4, domicileWidth=3.5, domicileHeight=2.5, domicilePlanFile="plan.svg", domicileModelFile="model.glb", id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "Domicile"
        assert self.instance.className == "Domicile"
        assert self.instance.isConform == True

    def test_creation(self):
        assert self.instance.domicileName == "maison"
        assert self.instance.domicilePlaces == [self.kitchen, self.bedroom, self.cellar]
        assert self.instance.domicilePlacesCount == 3
        assert self.instance.domicileRoomsFloors == [-1, 0, 1]

        domicile = Domicile()
        assert domicile.readOnly == True
        assert (domicile.domicileName, domicile.domicilePlaces, domicile.domicilePlacesCount, domicile.domicileRoomsFloors) == ("", [], 0, [])

        # the list given can be changed later without effect on the domicile
        places = [self.kitchen]
        domicile = Domicile(domicilePlaces=places)
        places.append(self.bedroom)
        assert domicile.domicilePlacesCount == 1

    def test_creation_with_bad_values(self):
        for values in ({"domicileName": 1}, {"domicileName": "a\nb"}, {"domicilePlaces": "bad"}, {"domicilePlaces": [1]}, {"domicilePlaces": [self.kitchen, self.kitchen]}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                Domicile(**values)

    def test_static_methods(self):
        assert Domicile.check_name_conformity("maison d'été") == True
        for name in ("", " a", "a\n", "a" * 101, 1, None):
            assert Domicile.check_name_conformity(name) == False, name

        assert Domicile.check_places_conformity([]) == True
        assert Domicile.check_places_conformity([self.kitchen, self.cellar]) == True
        for places in (None, (self.kitchen,), [None], [MainClass()], [self.kitchen, self.kitchen]):
            assert Domicile.check_places_conformity(places) == False, places

        assert Domicile.get_place_class("Room") is Room
        assert Domicile.get_place_class("DomicileTestRoom") is DomicileTestRoom
        assert Domicile.get_place_class("DomicileTestSmallRoom") is DomicileTestSmallRoom
        assert Domicile.get_place_class("Exterior") is Exterior
        assert Domicile.get_place_class("Place") is Place
        for name in ("MainClass", "Domicile", "", None):
            assert Domicile.get_place_class(name) is None, name

        assert Domicile.get_place_classes_names(self.garden) == ["Exterior", "Place"]
        assert Domicile.get_place_classes_names(DomicileTestSmallRoom()) == ["DomicileTestSmallRoom", "DomicileTestRoom", "Room", "Place"]

        assert Domicile.get_restored_attributes_names() == ["domicilePlaces"]

    def test_properties(self):
        self.instance.domicileName = "chalet"
        assert self.instance.domicileName == "chalet"
        self.instance.domicilePlaces = [self.bedroom]
        assert self.instance.domicilePlaces == [self.bedroom]
        assert self.instance.instanceVersion == 3

        with self.assertRaises(TypeError):
            self.instance.domicileName = "a\nb"
        with self.assertRaises(TypeError):
            self.instance.domicilePlaces = [self.bedroom, 1]
        assert (self.instance.domicileName, self.instance.domicilePlaces) == ("chalet", [self.bedroom])

        self.instance.domicileName = ""
        assert self.instance.isConform == True

        for name in ("domicilePlacesCount", "domicileRoomsFloors", "domicileRooms", "domicileExteriors"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 1)

        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.domicileName = "maison"
        with self.assertRaises(PermissionError):
            self.instance.domicilePlaces = []

    def test_floors_and_status(self):
        assert (self.instance.domicileFloorsCount, self.instance.domicileStatus) == (2, "occupied")
        assert (Domicile().domicileFloorsCount, Domicile().domicileStatus) == (0, "")

        for value in (0, 12):
            assert Domicile.check_floorsCount_conformity(value) == True
        for value in (-1, True, 1.5, "1", None):
            assert Domicile.check_floorsCount_conformity(value) == False
            with self.assertRaises(TypeError):
                self.instance.domicileFloorsCount = value
            with self.assertRaises(TypeError):
                Domicile(domicileFloorsCount=value)
        for value in (1, None, "a\nb"):
            with self.assertRaises(TypeError):
                self.instance.domicileStatus = value
            with self.assertRaises(TypeError):
                Domicile(domicileStatus=value)

        # a user can write its own status
        for status in DOMICILE_STATUSES + ["travaux", ""]:
            self.instance.domicileStatus = status
            assert self.instance.have_status(status) == True
            assert self.instance.have_status("unknown") == False

        self.instance.lock()
        for name, value in (("domicileFloorsCount", 1), ("domicileStatus", "empty"), ("domicileLength", 1), ("domicileWidth", 1), ("domicileHeight", 1), ("domicilePlanFile", "a.svg"), ("domicileModelFile", "a.glb")):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_rooms_and_exteriors(self):
        assert self.instance.add_place(self.garden) == True
        assert self.instance.domicileRooms == [self.kitchen, self.bedroom, self.cellar]
        assert self.instance.domicileExteriors == [self.garden]
        assert self.instance.domicilePlacesCount == 4
        assert self.instance.get_place(self.garden.exteriorId) is self.garden

        # an exterior does not have a floor
        assert self.instance.domicileRoomsFloors == [-1, 0, 1]
        assert self.garden not in self.instance.get_rooms_by_floor(0)

    def test_files(self):
        assert (self.instance.domicilePlanFile, self.instance.domicileModelFile) == ("plan.svg", "model.glb")
        assert (Domicile().domicilePlanFile, Domicile().domicileModelFile) == ("", "")
        assert Domicile.check_file_conformity("plans/plan.svg") == True

        for name in ("domicilePlanFile", "domicileModelFile"):
            for value in (1, None, "/plan.svg", "../plan.svg"):
                assert Domicile.check_file_conformity(value) == False
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                with self.assertRaises(TypeError):
                    Domicile(**{name: value})

    def test_dimensions(self):
        assert (self.instance.domicileLength, self.instance.domicileWidth, self.instance.domicileHeight) == (4.0, 3.5, 2.5)
        assert (self.instance.domicileSurface, self.instance.domicileVolume) == (14.0, 35.0)

        # the dimensions are optional
        instance = Domicile(readOnly=False)
        assert (instance.domicileLength, instance.domicileWidth, instance.domicileHeight, instance.domicileSurface, instance.domicileVolume) == (None, None, None, None, None)
        assert instance.isConform == True
        instance.domicileLength = 4
        assert (type(instance.domicileLength), instance.domicileSurface) == (float, None)
        instance.domicileWidth = 2
        assert (instance.domicileSurface, instance.domicileVolume) == (8.0, None)

        for name in ("domicileLength", "domicileWidth", "domicileHeight"):
            for value in (0, -1, True, "4", float("nan"), float("inf"), 10 ** 400):
                assert Domicile.check_dimension_conformity(value) == False
                with self.assertRaises(TypeError):
                    setattr(instance, name, value)
                with self.assertRaises(TypeError):
                    Domicile(**{name: value})
            setattr(instance, name, None)
            assert getattr(instance, name) is None

        for name in ("domicileSurface", "domicileVolume", "domicileId"):
            with self.assertRaises(PermissionError):
                setattr(instance, name, 1)

    def test_id(self):
        assert self.instance.domicileId == self.instance.uuid
        assert self.instance.to_dict()["domicileId"] == self.instance.uuid
        assert Domicile.__init_from_dict__(self.instance.to_dict()).domicileId == self.instance.domicileId
        assert self.instance.clone().domicileId != self.instance.domicileId

    def test_places_of_a_locked_domicile(self):
        # unlocked domicile: the list is a copy, the places are the ones of the domicile
        self.instance.domicilePlaces.clear()
        assert self.instance.domicilePlacesCount == 3
        assert self.instance.domicilePlaces[0] is self.kitchen

        # locked domicile: the places are copies, with the same uuid
        self.instance.lock()
        place = self.instance.get_place(self.kitchen.uuid)
        assert place is not self.kitchen
        assert (place, place.uuid) == (self.kitchen, self.kitchen.uuid)

        place.placeName = "garage"
        assert self.instance.domicilePlaces[0].placeName == "Cuisine"

    def test_check_methods(self):
        for name, badValue in (("domicileName", 1), ("domicilePlaces", [1]), ("domicileFloorsCount", -1), ("domicileStatus", 1), ("domicileLength", "4"), ("domicileWidth", 0), ("domicileHeight", True), ("domicilePlanFile", "../a"), ("domicileModelFile", 1)):
            value = getattr(self.instance, f"_{name}")
            assert getattr(self.instance, f"check_{name}_conformity")() == True

            setattr(self.instance, f"_{name}", badValue)
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert self.instance.isConform == False
            assert self.instance.to_dict() == {}

            setattr(self.instance, f"_{name}", value)
            assert self.instance.isConform == True

    def test_have_and_get_methods(self):
        assert self.instance.have_place(self.bedroom.uuid) == True
        assert self.instance.get_place(self.bedroom.uuid) is self.bedroom

        for uuid in ("unknown", "", None):
            assert self.instance.have_place(uuid) == False
            assert self.instance.get_place(uuid) is None

        assert self.instance.get_places_by_name("cuisine") == [self.kitchen]
        assert self.instance.get_places_by_name("salon") == []
        assert self.instance.get_places_by_name(None) == []
        assert self.instance.get_places_by_type("bedroom") == [self.bedroom]
        assert self.instance.get_places_by_type("garage") == []
        assert self.instance.get_rooms_by_floor(-1) == [self.cellar]
        assert self.instance.get_rooms_by_floor(5) == []

    def test_add_place(self):
        # two places can have the same name
        secondBedroom = Room(placeName="chambre")
        assert self.instance.add_place(secondBedroom) == True
        assert self.instance.domicilePlaces[-1] is secondBedroom
        assert len(self.instance.get_places_by_name("chambre")) == 2
        assert self.instance.instanceVersion == 2

        for place in (secondBedroom, None, "salon", MainClass()):
            assert self.instance.add_place(place) == False
        assert self.instance.domicilePlacesCount == 4

        self.instance.lock()
        assert self.instance.add_place(Room()) == False

    def test_remove_place(self):
        assert self.instance.remove_place(self.bedroom.uuid) == True
        assert self.instance.domicilePlaces == [self.kitchen, self.cellar]
        assert self.instance.instanceVersion == 2
        assert self.instance.remove_place(self.bedroom.uuid) == False
        assert self.instance.remove_place(None) == False

        self.instance.lock()
        assert self.instance.remove_place(self.kitchen.uuid) == False
        assert self.instance.domicilePlacesCount == 2

    def test_restore_methods(self):
        kitchenData = {"placeClassesNames": ["Room", "Place"], "placeData": self.kitchen.to_dict()}
        cellarData = {"placeClassesNames": ["DomicileTestRoom", "Room", "Place"], "placeData": self.cellar.to_dict()}
        gardenData = {"placeClassesNames": ["Exterior", "Place"], "placeData": self.garden.to_dict()}

        assert self.instance.restore_places([cellarData, kitchenData, gardenData]) == True
        assert [type(place) for place in self.instance.domicilePlaces] == [DomicileTestRoom, Room, Exterior]
        assert [place.uuid for place in self.instance.domicilePlaces] == [self.cellar.uuid, self.kitchen.uuid, self.garden.uuid]

        for placesData, error in (("bad", TypeError), ([{}], KeyError), ([{**kitchenData, "placeClassesNames": "Room"}], TypeError), ([{**kitchenData, "placeClassesNames": [1, "Room"]}], TypeError), ([{**kitchenData, "placeClassesNames": []}], ValueError), ([{**kitchenData, "placeData": {}}], KeyError), ([kitchenData, kitchenData], TypeError)):
            with self.assertRaises(error):
                self.instance.restore_places(placesData)
        assert self.instance.domicilePlacesCount == 3

        # unknown class, then class of a mod which fails: the first known mother replaces it
        place = self.instance.restore_place(["UnknownRoom", "Room", "Place"], self.cellar.to_dict())
        assert (type(place), place.roomFloor) == (Room, -1)
        with mock.patch.object(DomicileTestRoom, "restore_informations", side_effect=RuntimeError("mod")):
            assert type(self.instance.restore_place(["DomicileTestRoom", "Room", "Place"], self.cellar.to_dict())) is Room

        # bad data: the floor must not be lost silently
        with self.assertRaises(TypeError):
            self.instance.restore_place(["Room", "Place"], {**self.kitchen.to_dict(), "roomFloor": "bad"})

    def test_update(self):
        assert self.instance.update({"domicileName": "chalet", "domicilePlaces": [self.bedroom], "domicileFloorsCount": 1, "domicileStatus": "night", "domicileLength": 10, "domicileWidth": 5, "domicileHeight": 6, "domicilePlanFile": "new.svg", "domicileModelFile": "new.glb", "description": "new", "unknown": 1}) == True
        assert (self.instance.domicileName, self.instance.domicilePlaces, self.instance.description) == ("chalet", [self.bedroom], "new")
        assert (self.instance.domicileFloorsCount, self.instance.domicileStatus, self.instance.domicileVolume) == (1, "night", 300.0)
        assert (self.instance.domicilePlanFile, self.instance.domicileModelFile) == ("new.svg", "new.glb")

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"domicilePlaces": "bad"})

        self.instance.lock()
        assert self.instance.update({"domicileName": "maison"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert data["domicileName"] == "maison"
        assert [place["placeClassesNames"][0] for place in data["domicilePlaces"]] == ["Room", "Room", "DomicileTestRoom"]
        assert data["domicilePlaces"][0]["placeData"] == self.kitchen.to_dict()

        domicile = Domicile(readOnly=False)
        assert domicile.from_dict(data) == True
        assert domicile == self.instance

        assert domicile.from_dict({**data, "domicileName": "chalet", "domicilePlaces": [1]}) == False
        assert domicile.from_dict({"domicileName": "chalet"}) == False
        assert domicile.from_dict("bad") == False
        assert domicile == self.instance

        domicile.lock()
        assert domicile.from_dict(data) == False

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict({**data, "domicileName": "chalet", "domicilePlaces": []}) == False
        assert (self.instance.domicileName, self.instance.domicilePlacesCount) == ("maison", 3)

    def test__str__(self):
        text = str(self.instance)
        for line in ("domicileName: maison", "domicileFloorsCount: 2", "domicileStatus: occupied", f"domicileId: {self.instance.uuid}"):
            assert line in text
        assert "domicilePlaces: ['Cuisine', 'chambre', 'cave']" in text

        self.instance._domicileName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
