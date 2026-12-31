"""extra import"""
import unittest

"""core imports"""
from classes.monitors.placeMonitor import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeMonitor_s(PlacesTests, unittest.TestCase):
    """
        security testing class of the PlaceMonitor

            heritage:
                PlacesTests

            test list:
                the address of a sensor is never in the events
                the values of the places are never saved with the monitor
                the results given are copies
    """

    def setUp(self):
        PlacesTests.setUp(self)
        self.deviceManager = self.create_device_manager()
        self.monitor = PlaceMonitor(monitorName="places", readOnly=False)
        assert self.monitor.set_domicile_manager(self.create_manager()) == self.monitor.set_device_manager(self.deviceManager) == True
        self.sensor = self.create_measure_sensor("temperature", 20, self.room.placeId, "capteur-secret")
        self.sensor.homeAutomationDeviceAddress = "adresse-secrete"
        assert self.deviceManager.add_device(self.sensor) == self.monitor.check() == True

    def test_security_address(self):
        self.monitor.on_event = self.receivedEvents.append
        assert self.deviceManager.confirm_value(self.sensor.uuid, "measure", 25) == self.monitor.check() == True
        assert len(self.receivedEvents) == 1
        assert "adresse-secrete" not in self.receivedEvents[0].to_json() + str(self.receivedEvents[0])

    def test_security_never_saved(self):
        assert "Salon" not in self.monitor.to_json()
        loadedMonitor = PlaceMonitor.__init_from_json__(self.monitor.to_json())
        assert loadedMonitor.domicileManager is loadedMonitor.deviceManager is None
        assert loadedMonitor.monitorPlaceCount == 0

    def test_security_copies(self):
        self.monitor.get_place_measures(self.room.placeId)["temperature"]["value"] = 1000
        assert self.monitor.get_place_measures(self.room.placeId)["temperature"]["value"] == 20
