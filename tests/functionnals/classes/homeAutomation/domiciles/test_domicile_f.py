"""extra import"""
import os
import tempfile
import unittest
from unittest import mock

"""core imports"""
from globalValues import DOMICILE_STATUS_HOLIDAY
from globalValues import EXTERIOR_TYPE_GARDEN
from globalValues import ROOM_TYPE_BEDROOM
from globalValues import ROOM_TYPE_KITCHEN
from classes.homeAutomation.domiciles.domicile import *
from classes.messages.message import Message
from classes.registries.classRegistry import ClassRegistry

class PaintedTestRoom(Room):
    """
        example of mod: a place which knows the color of its walls
    """
    @property
    def color(self):
        return self.extraData.get("color", "")


class Test_domicile_f(unittest.TestCase):
    """
        functional testing class of the Domicile

            test scenarios:
                1. A domicile is described, a place changes its name, another is removed
                2. A domicile is saved in a file, then loaded after a restart
                3. homeAutomationSystem sends the domicile to homeAutomationEngine in a signed message
                4. A mod adds its own class of place, then it is disabled, then it comes back
                5. A domicile is cloned: its places keep their uuid
    """

    def setUp(self):
        self.kitchen = Room(placeName="cuisine", placeType=ROOM_TYPE_KITCHEN, readOnly=False)
        self.bedroom = PaintedTestRoom(placeName="chambre d'été", placeType=ROOM_TYPE_BEDROOM, extraData={"color": "blue"}, readOnly=False)
        self.garden = Exterior(placeName="jardin", placeType=EXTERIOR_TYPE_GARDEN, placeLength=20, placeWidth=10, readOnly=False)
        self.domicile = Domicile(domicileName="maison", domicilePlaces=[self.kitchen, self.bedroom, self.garden], domicileFloorsCount=1, readOnly=False)

    def test_functional_life_of_a_domicile(self):
        # a device only keeps the placeId of its place
        placeId = self.kitchen.placeId

        self.domicile.get_place(placeId).placeName = "grande cuisine"
        assert self.domicile.get_place(placeId).placeName == "grande cuisine"
        assert self.domicile.get_places_by_type(ROOM_TYPE_KITCHEN) == [self.kitchen]

        # everybody leaves for the holidays
        self.domicile.domicileStatus = DOMICILE_STATUS_HOLIDAY
        assert self.domicile.have_status(DOMICILE_STATUS_HOLIDAY) == True

        assert self.domicile.remove_place(placeId) == True
        assert self.domicile.get_place(placeId) is None
        assert self.domicile.domicilePlaces == [self.bedroom, self.garden]

    def test_functional_saved_domicile(self):
        with tempfile.TemporaryDirectory() as folder:
            filePath = os.path.join(folder, "domicile.json")

            with open(filePath, "w", encoding="utf-8") as file:
                file.write(self.domicile.to_json())
            with open(filePath, "r", encoding="utf-8") as file:
                loaded = Domicile.__init_from_json__(file.read())

        assert loaded == self.domicile
        assert loaded.uuid == self.domicile.domicileId
        assert [place.placeId for place in loaded.domicilePlaces] == [self.kitchen.placeId, self.bedroom.placeId, self.garden.placeId]
        assert loaded.get_place(self.bedroom.placeId).color == "blue"

    def test_functional_domicile_sent_to_the_engine(self):
        secretKey = Message.create_secret_key()
        registry = ClassRegistry()

        message = Message(messageSender="system", messageRecipient="engine", messageSubject="domicile", readOnly=False)
        assert message.set_content_from_instance(self.domicile, registry) == True
        assert message.sign(secretKey) == True

        received = Message.__init_from_bytes__(message.to_bytes())
        assert received.check_signature(secretKey) == True
        domicile = received.create_content_instance(registry, Domicile)

        assert type(domicile) is Domicile
        assert (domicile, domicile.domicileId, domicile.checksum) == (self.domicile, self.domicile.domicileId, self.domicile.checksum)
        assert domicile.get_place(self.kitchen.placeId).placeName == "cuisine"

    def test_functional_mod_disabled_then_enabled(self):
        data = self.domicile.to_dict()

        # the mod is disabled: its class does not exist, the place is still there with its data
        with mock.patch.object(Domicile, "get_place_class", side_effect=lambda name: {"Room": Room, "Exterior": Exterior, "Place": Place}.get(name)):
            loaded = Domicile.__init_from_dict__(data)
            assert type(loaded.get_place(self.bedroom.placeId)) is Room
            assert loaded.get_place(self.bedroom.placeId).extraData == {"color": "blue"}
            savedAgain = loaded.to_dict()

        # the mod comes back: the place takes back its class
        place = Domicile.__init_from_dict__(savedAgain).get_place(self.bedroom.placeId)
        assert type(place) is PaintedTestRoom
        assert place.color == "blue"

    def test_functional_cloned_domicile(self):
        clone = self.domicile.clone()

        assert clone.domicileName == self.domicile.domicileName
        assert clone.uuid != self.domicile.domicileId
        assert [place.placeId for place in clone.domicilePlaces] == [self.kitchen.placeId, self.bedroom.placeId, self.garden.placeId]

        # the places of the clone are not the ones of the first domicile
        clone.get_place(self.kitchen.placeId).placeName = "garage"
        assert self.kitchen.placeName == "cuisine"
