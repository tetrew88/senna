"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.monitors.domicileMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testStorages import *

class Test_domicileMonitor_u(DomicilesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitor

            heritage:
                DomicilesTests
                CommonClassTests_u

            test list:
                creation
                properties
                set domicile manager
                first check
                changes
                damaged domicile
                domiciles not available
                start and stop
                error during a check
                get event classes
    """

    coreClass = DomicileMonitor

    def setUp(self):
        DomicilesTests.setUp(self)
        self.manager = self.create_manager()
        self.manager.on_event = lambda event: None
        self.monitor = DomicileMonitor(monitorName="domiciles", monitorInterval=60, readOnly=False)
        self.instance = self.monitor
        self.monitor.on_event = self.receivedEvents.append
        assert self.monitor.set_domicile_manager(self.manager) == True

    def test_creation(self):
        assert self.monitor.isConform == True
        assert isinstance(self.monitor, Monitor) == True

        with self.assertRaises(TypeError):
            DomicileMonitor(monitorName=1)

    def test_properties(self):
        assert self.monitor.domicileManager is self.manager
        assert (self.monitor.monitorDomicileCount, self.monitor.monitorPlaceCount, self.monitor.get_watched_domiciles()) == (0, 0, [])
        assert self.monitor.check() == True
        assert (self.monitor.monitorDomicileCount, self.monitor.monitorPlaceCount) == (1, 2)
        assert "monitorPlaceCount: 2" in str(self.monitor)

        for name in ["domicileManager", "monitorDomicileCount", "monitorPlaceCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

        self.monitor._monitorName = 1
        assert str(self.monitor) == "class not conform"

    def test_set_domicile_manager(self):
        assert self.monitor.check() == True
        assert self.monitor.set_domicile_manager("not_a_manager") == DomicileMonitor().set_domicile_manager(self.manager) == False
        assert self.monitor.monitorDomicileCount == 1
        assert self.monitor.set_domicile_manager(self.manager) == True
        assert self.monitor.monitorDomicileCount == 0
        assert DomicileMonitor(readOnly=False).check() == False

    def test_changes(self):
        # the first check only learns
        assert self.monitor.check() == self.monitor.check() == True
        assert self.get_events_names() == []

        chalet = self.manager.create_domicile("Chalet")
        assert self.manager.set_domicile_status(self.domicileId, "night") == self.manager.remove_place(self.room.placeId) == True
        assert self.monitor.check() == True
        assert (self.receivedEvents[0].domicileOldValue, self.receivedEvents[0].domicileNewValue) == ("occupied", "night")
        assert self.get_events_names() == ["DomicileStatusChanged", "DomicilePlaceRemoved", "DomicileRegistered"]

        assert self.manager.remove_domicile(chalet.domicileId) == self.monitor.check() == True
        assert self.receivedEvents[0].targetDomicileName == "Chalet"
        assert self.get_events_names() == ["DomicileUnregistered"]

    def test_damaged_domicile(self):
        assert self.monitor.check() == True
        storage = self.manager._elementStorage
        element = storage.read_element(self.domicileId)
        assert storage.save_element({"uuid": self.domicileId}) == storage.save_element({"uuid": "unknown"}) == True

        # signaled one time, and never signaled as removed
        assert self.monitor.check() == self.monitor.check() == False
        assert [(event.targetDomicileName, event.targetClassUuid) for event in self.receivedEvents] == [("Maison", self.domicileId), ("", "unknown")]
        assert self.get_events_names() == ["FailedLoadDomicile"] * 2
        assert self.monitor.monitorDomicileCount == 1

        assert storage.save_element(element) == storage.remove_element("unknown") == self.monitor.check() == True
        assert self.get_events_names() == []

    def test_domiciles_not_available(self):
        assert self.monitor.check() == True

        with mock.patch.object(self.manager, "read_domiciles", return_value=None):
            assert self.monitor.check() == self.monitor.check() == False
        assert self.receivedEvents[0].subEvent == "domiciles not available"
        assert self.get_events_names() == ["FailedCheckDomiciles"]
        assert self.monitor.check() == True
        assert self.get_events_names() == []

    def test_start_and_stop(self):
        assert self.monitor.start() == self.monitor.stop() == True
        assert self.get_events_names() == ["DomicileMonitorStarted", "DomicileMonitorStopped"]

    def test_error_during_a_check(self):
        with mock.patch.object(self.manager, "read_domiciles", side_effect=ValueError("valeur-secrete")):
            assert self.monitor.check() == False
        assert self.receivedEvents[0].subEvent == "ValueError"

    def test_get_event_classes(self):
        assert self.monitor.get_event_classes().keys() == Monitor().get_event_classes().keys()

        for eventClass in self.monitor.get_event_classes().values():
            assert "Domicile" in eventClass.__name__

    def test_event_text(self):
        assert self.monitor.check() == self.manager.add_place(self.domicileId, Room(placeName="Cuisine")) == self.monitor.check() == True
        assert self.monitor.get_event_text(self.receivedEvents[0]) == "domicile place added: Maison: Cuisine"