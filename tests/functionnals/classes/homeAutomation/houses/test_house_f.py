"""extra import"""
import os
import tempfile
import unittest
from unittest import mock

"""core imports"""
from globalValues import HOUSE_ROOM_TYPE_GARDEN
from globalValues import HOUSE_ROOM_TYPE_KITCHEN
from classes.homeAutomation.houses.house import *
from classes.messages.message import Message
from classes.registries.classRegistry import ClassRegistry

class MeasuredTestRoom(HouseRoom):
    """
        example of mod: a room which knows its surface
    """
    @property
    def surface(self):
        return self.extraData.get("surface", 0)


class Test_house_f(unittest.TestCase):
    """
        functional testing class of the House

            test scenarios:
                1. A house is described, a room changes its name, another is removed
                2. A house is saved in a file, then loaded after a restart
                3. homeAutomationSystem sends the house to homeAutomationEngine in a signed message
                4. A mod adds its own class of room, then it is disabled, then it comes back
                5. A house is cloned: its rooms keep their uuid
    """

    def setUp(self):
        self.kitchen = HouseRoom(houseRoomName="cuisine", houseRoomType=HOUSE_ROOM_TYPE_KITCHEN, readOnly=False)
        self.garden = MeasuredTestRoom(houseRoomName="jardin d'été", houseRoomType=HOUSE_ROOM_TYPE_GARDEN, extraData={"surface": 250}, readOnly=False)
        self.house = House(houseName="maison", houseRooms=[self.kitchen, self.garden], readOnly=False)

    def test_functional_life_of_a_house(self):
        # a device only keeps the uuid of its room
        roomUuid = self.kitchen.uuid

        self.house.get_room(roomUuid).houseRoomName = "grande cuisine"
        assert self.house.get_room(roomUuid).houseRoomName == "grande cuisine"
        assert self.house.get_rooms_by_type(HOUSE_ROOM_TYPE_KITCHEN) == [self.kitchen]

        assert self.house.remove_room(roomUuid) == True
        assert self.house.get_room(roomUuid) is None
        assert self.house.houseRooms == [self.garden]

    def test_functional_saved_house(self):
        with tempfile.TemporaryDirectory() as folder:
            filePath = os.path.join(folder, "house.json")

            with open(filePath, "w", encoding="utf-8") as file:
                file.write(self.house.to_json())
            with open(filePath, "r", encoding="utf-8") as file:
                loaded = House.__init_from_json__(file.read())

        assert loaded == self.house
        assert loaded.uuid == self.house.uuid
        assert [room.uuid for room in loaded.houseRooms] == [self.kitchen.uuid, self.garden.uuid]
        assert loaded.get_room(self.garden.uuid).surface == 250

    def test_functional_house_sent_to_the_engine(self):
        secretKey = Message.create_secret_key()
        registry = ClassRegistry()

        message = Message(messageSender="system", messageRecipient="engine", messageSubject="house", readOnly=False)
        assert message.set_content_from_instance(self.house, registry) == True
        assert message.sign(secretKey) == True

        received = Message.__init_from_bytes__(message.to_bytes())
        assert received.check_signature(secretKey) == True
        house = received.create_content_instance(registry, House)

        assert type(house) is House
        assert (house, house.uuid, house.checksum) == (self.house, self.house.uuid, self.house.checksum)
        assert house.get_room(self.kitchen.uuid).houseRoomName == "cuisine"

    def test_functional_mod_disabled_then_enabled(self):
        data = self.house.to_dict()

        # the mod is disabled: its class does not exist, the room is still there with its data
        with mock.patch.object(House, "get_room_class", side_effect=lambda name: HouseRoom if name == "HouseRoom" else None):
            loaded = House.__init_from_dict__(data)
            assert type(loaded.get_room(self.garden.uuid)) is HouseRoom
            assert loaded.get_room(self.garden.uuid).extraData == {"surface": 250}
            savedAgain = loaded.to_dict()

        # the mod comes back: the room takes back its class
        room = House.__init_from_dict__(savedAgain).get_room(self.garden.uuid)
        assert type(room) is MeasuredTestRoom
        assert room.surface == 250

    def test_functional_cloned_house(self):
        clone = self.house.clone()

        assert clone.houseName == self.house.houseName
        assert clone.uuid != self.house.uuid
        assert [room.uuid for room in clone.houseRooms] == [self.kitchen.uuid, self.garden.uuid]

        # the rooms of the clone are not the ones of the first house
        clone.get_room(self.kitchen.uuid).houseRoomName = "garage"
        assert self.kitchen.houseRoomName == "cuisine"
