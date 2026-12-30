"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.domicileManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testStorages import *

class Test_domicileManager_u(DomicilesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the DomicileManager

            heritage:
                DomicilesTests
                CommonClassTests_u

            test list:
                creation
                create computer manager
                read domiciles
                create and add a domicile
                remove a domicile
                change a domicile
                setters
                failures
                update a domicile
                places
                update a place
                storage which refuses to write
                get event classes
                event text
    """

    coreClass = DomicileManager

    def setUp(self):
        DomicilesTests.setUp(self)
        self.manager = self.create_manager()
        self.instance = self.manager

    def test_creation(self):
        assert self.instance.isConform == True
        assert isinstance(self.instance, HomeAutomationManager) == True

        with self.assertRaises(TypeError):
            DomicileManager(managerName=1)

    def test_create_computer_manager(self):
        directory = os.path.join(self.directory, "domiciles")
        manager = DomicileManager.create_computer_manager(directory)
        assert manager.is_available() == True
        assert manager.create_domicile("Maison").domicileName == "Maison"
        assert DomicileManager.create_computer_manager(directory).get_domiciles()[0].domicileName == "Maison"
        assert {"domiciles.sen", "domiciles.key", "domiciles.log"} <= set(os.listdir(directory))

    def test_read_domiciles(self):
        manager = DomicileManager(readOnly=False)
        assert manager.read_domiciles() is manager.get_domiciles() is manager.get_domicile(self.domicileId) is None
        assert manager.get_domiciles_by_name("Maison") == []

        assert [domicile.domicileName for domicile in self.manager.get_domiciles()] == ["Maison"]
        assert self.manager.get_domicile(self.domicileId).domicilePlacesCount == 2
        assert self.manager.get_domicile("unknown") is None
        assert len(self.manager.get_domiciles_by_name("maison")) == 1
        assert self.manager.get_domiciles_by_name(None) == []

        # a damaged domicile does not hide the others
        assert self.manager._elementStorage.save_element({"uuid": "damaged"}) == True
        assert self.manager.read_domiciles()["damagedUuids"] == ["damaged"]
        assert len(self.manager.get_domiciles()) == 1
        assert self.manager.set_domicile_status("damaged", "night") == False
        assert self.receivedEvents[0].subEvent == "domicile damaged"
        assert self.get_events_names() == ["FailedChangeDomicileStatus"]

    def test_create_and_add(self):
        assert self.manager.create_domicile(1) is None
        assert self.manager.add_domicile("not_a_domicile") == False
        assert self.get_events_names() == ["FailedRegisterDomicile"] * 2

        domicile = Domicile(domicileName="Chalet", domicilePlaces=[Room(placeName="Chambre")])
        assert self.manager.add_domicile(domicile) == True
        assert self.receivedEvents[0].targetDomicileName == "Chalet"
        assert self.manager.add_domicile(domicile) == False
        assert self.receivedEvents[1].subEvent == "domicile already exists"
        assert self.manager.add_domicile(Domicile(domicileName="Copie", domicilePlaces=[self.room])) == False
        assert self.receivedEvents[2].domicilePlaceName == "Salon"
        assert self.get_events_names() == ["DomicileRegistered", "FailedRegisterDomicile", "DomicilePlaceAlreadyExists"]

        assert DomicileManager().create_domicile("Maison") is None

    def test_remove(self):
        assert self.manager.remove_domicile("unknown") == self.manager.remove_domicile(None) == False
        assert self.receivedEvents[0].targetClassUuid == "unknown"
        assert self.manager.remove_domicile(self.domicileId) == True
        assert self.get_events_names() == ["DomicileNotFound", "DomicileNotFound", "DomicileUnregistered"]
        assert self.manager.get_domiciles() == []

    def test_change_domicile(self):
        assert self.manager.change_domicile(self.domicileId, lambda domicile: domicile.update({"tags": ["family"]})) == True
        assert self.receivedEvents[0].subEvent == "changed: tags"
        assert self.get_events_names() == ["DomicileUpdated"]

        # nothing to change: nothing to signal
        assert self.manager.change_domicile(self.domicileId, lambda domicile: True) == True
        assert self.get_events_names() == []

        def fail(domicile):
            raise ValueError("valeur-secrete")

        for method in [fail, lambda domicile: False, lambda domicile: Domicile()]:
            assert self.manager.change_domicile(self.domicileId, method) == False
            assert self.receivedEvents[0].subEvent == "value not conform"
            assert self.get_events_names() == ["FailedUpdateDomicile"]

    def test_setters(self):
        assert self.manager.rename_domicile(self.domicileId, "Grande maison") == True
        assert self.manager.set_domicile_status(self.domicileId, "holiday") == True
        assert self.manager.set_domicile_floors_count(self.domicileId, 2) == True
        assert self.manager.set_domicile_dimensions(self.domicileId, 12, 8) == True
        assert self.manager.set_domicile_files(self.domicileId, "plan.svg", "model.glb") == True
        assert [(type(event).__name__, event.domicileAttributeName, event.domicileOldValue, event.domicileNewValue) for event in self.receivedEvents] == [
            ("DomicileRenamed", "domicileName", "Maison", "Grande maison"),
            ("DomicileStatusChanged", "domicileStatus", "occupied", "holiday"),
            ("DomicileFloorsCountChanged", "domicileFloorsCount", "1", "2"),
            ("DomicileDimensionsChanged", "domicileLength", "", "12.0"),
            ("DomicileDimensionsChanged", "domicileWidth", "", "8.0"),
            ("DomicileFilesChanged", "domicileModelFile", "", "model.glb"),
            ("DomicileFilesChanged", "domicilePlanFile", "", "plan.svg")
        ]
        assert self.receivedEvents[1].targetDomicileStatus == "holiday"
        domicile = self.manager.get_domicile(self.domicileId)
        assert (domicile.domicileName, domicile.domicileStatus, domicile.domicileFloorsCount, domicile.domicileSurface) == ("Grande maison", "holiday", 2, 96)

    def test_failures_of_the_setters(self):
        assert self.manager.rename_domicile(self.domicileId, 1) == False
        assert self.manager.set_domicile_status(self.domicileId, 5) == False
        assert self.manager.set_domicile_floors_count(self.domicileId, -1) == False
        assert self.manager.set_domicile_dimensions(self.domicileId, -1) == False
        assert self.manager.set_domicile_files(self.domicileId, 1) == False
        assert (self.receivedEvents[1].domicileNewValue, self.receivedEvents[1].targetDomicileStatus) == ("5", "occupied")
        assert self.get_events_names() == ["FailedRenameDomicile", "FailedChangeDomicileStatus", "FailedChangeDomicileFloorsCount", "FailedChangeDomicileDimensions", "FailedChangeDomicileFiles"]

        for domicileId in ["unknown", None]:
            assert self.manager.set_domicile_status(domicileId, "night") == False
            assert self.get_events_names() == ["DomicileNotFound"]

    def test_update_domicile(self):
        domicile = self.manager.get_domicile(self.domicileId)
        domicile.domicileStatus = "night"
        domicile.get_place(self.room.placeId).placeName = "Grand salon"
        assert self.manager.update_domicile(domicile) == True
        assert self.receivedEvents[1].subEvent == "domicile: Maison"
        assert self.get_events_names() == ["DomicileStatusChanged", "RoomRenamed"]

        other = Domicile(domicileName="Chalet", readOnly=False)
        assert self.manager.update_domicile(other) == self.manager.update_domicile(None) == False
        assert self.get_events_names() == ["DomicileNotFound", "FailedUpdateDomicile"]

        assert self.manager.add_domicile(other) == other.add_place(self.room) == True
        assert self.manager.update_domicile(other) == False
        assert self.get_events_names() == ["DomicileRegistered", "DomicilePlaceAlreadyExists"]

    def test_places(self):
        assert self.manager.get_place(self.room.placeId).placeName == "Salon"
        assert self.manager.get_place_domicile(self.room.placeId).domicileId == self.domicileId
        assert self.manager.get_place("unknown") is self.manager.get_place_domicile("unknown") is None

        kitchen = Room(placeName="Cuisine")
        assert self.manager.add_place(self.domicileId, "not_a_place") == self.manager.add_place(self.domicileId, self.room) == self.manager.add_place("unknown", kitchen) == False
        assert self.get_events_names() == ["FailedAddDomicilePlace", "DomicilePlaceAlreadyExists", "DomicileNotFound"]

        assert self.manager.add_place(self.domicileId, kitchen) == self.manager.remove_place(kitchen.placeId) == True
        assert self.manager.remove_place(kitchen.placeId) == self.manager.remove_place(None) == False
        assert [event.domicilePlaceId for event in self.receivedEvents] == [kitchen.placeId] * 3 + [""]
        assert self.get_events_names() == ["DomicilePlaceAdded", "DomicilePlaceRemoved", "DomicilePlaceNotFound", "DomicilePlaceNotFound"]

    def test_update_place(self):
        place = Place(placeName="Endroit")
        assert self.manager.add_place(self.domicileId, place) == True
        self.receivedEvents.clear()

        for placeId, name in [(self.room.placeId, "RoomTypeChanged"), (self.exterior.placeId, "ExteriorTypeChanged"), (place.placeId, "PlaceTypeChanged")]:
            changedPlace = self.manager.get_place(placeId)
            changedPlace.placeType = "other"
            assert self.manager.update_place(changedPlace) == True
            assert self.get_events_names() == [name]
        assert [changedPlace.placeName for changedPlace in self.manager.get_domicile(self.domicileId).domicilePlaces] == ["Salon", "Jardin", "Endroit"]

        room = self.manager.get_place(self.room.placeId)
        room.roomFloor = 1
        room.tags = ["family"]
        assert self.manager.update_place(room) == True
        assert (self.receivedEvents[0].placeOldValue, self.receivedEvents[0].placeNewValue, self.receivedEvents[1].subEvent) == ("0", "1", "changed: tags")
        assert self.get_events_names() == ["RoomFloorChanged", "RoomUpdated"]

        room._placeName = 1
        assert self.manager.update_place(room) == self.manager.update_place(None) == self.manager.update_place(Room(placeName="Cuisine")) == False
        assert self.get_events_names() == ["FailedUpdatePlace", "FailedUpdatePlace", "DomicilePlaceNotFound"]

    def test_storage_which_refuses_to_write(self):
        self.room.placeName = "Grand salon"

        with mock.patch.object(self.manager._elementStorage, "write_data", return_value=False):
            assert self.manager.create_domicile("Chalet") is None
            assert self.manager.remove_domicile(self.domicileId) == False
            assert self.manager.set_domicile_status(self.domicileId, "night") == False
            assert self.manager.add_place(self.domicileId, Room()) == self.manager.remove_place(self.room.placeId) == self.manager.update_place(self.room) == False
        assert {event.subEvent for event in self.receivedEvents} == {"domicile not saved"}
        assert self.get_events_names() == ["FailedRegisterDomicile", "FailedUnregisterDomicile", "FailedChangeDomicileStatus", "FailedAddDomicilePlace", "FailedRemoveDomicilePlace", "FailedUpdateRoom"]

        with mock.patch.object(self.manager._elementStorage, "read_data", return_value=None):
            assert self.manager.create_domicile("Chalet") is None
            assert self.manager.set_domicile_status(self.domicileId, "night") == False
        assert {event.subEvent for event in self.receivedEvents} == {"domiciles not available"}

    def test_get_event_classes(self):
        for operation, eventClass in self.manager.get_event_classes().items():
            assert issubclass(eventClass, Error) == (operation.startswith("failed") or operation in ["notFound", "placeNotFound", "placeAlreadyExists"])

    def test_event_text(self):
        assert self.manager.set_domicile_status(self.domicileId, "night") == True
        assert self.manager.get_event_text(self.receivedEvents[0]) == "domicile status changed: Maison"
        assert self.manager.add_place(self.domicileId, Room(placeName="Cuisine")) == True
        assert self.manager.get_event_text(self.receivedEvents[1]) == "domicile place added: Maison: Cuisine"