"""extra import"""
import time
import unittest

"""core imports"""
from classes.monitors.placeMonitor import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeMonitor_f(PlacesTests, unittest.TestCase):
    """
        functional testing class of the PlaceMonitor

            heritage:
                PlacesTests

            test list:
                in the background, a sensor of the room is signaled without waiting for the next check
    """

    def test_scenario_request_check(self):
        domicileManager = self.create_manager()
        deviceManager = self.create_device_manager()
        sensor = self.create_measure_sensor("temperature", 20, self.room.placeId)
        assert deviceManager.add_device(sensor) == True
        texts = []

        class HomeMonitor(PlaceMonitor):
            """
                example of program: it writes the temperature of the rooms
            """
            def on_event(self, event):
                if isinstance(event, PlaceMeasureChanged):
                    texts.append(f"{event.targetPlaceName}: {event.placeNewValue} {event.extraData['unit']}")

        monitor = HomeMonitor(monitorName="places", monitorInterval=600, logFilePath=os.path.join(self.directory, "logs", "places.log"), readOnly=False)
        assert monitor.set_domicile_manager(domicileManager) == monitor.set_device_manager(deviceManager) == True
        self.addCleanup(monitor.stop)

        # each change of a sensor wakes up the monitor
        deviceManager.on_event = lambda event: monitor.request_check()
        assert monitor.start() == True
        limit = time.monotonic() + 30

        while monitor.get_place_measures(self.room.placeId) == {} and time.monotonic() < limit:
            time.sleep(0.02)

        assert deviceManager.confirm_value(sensor.uuid, "measure", 23) == True

        while texts == [] and time.monotonic() < limit:
            time.sleep(0.02)

        assert monitor.stop() == True
        assert texts == ["Salon: 23 °C"]

        with open(monitor.logFilePath, encoding="utf-8") as logFile:
            assert "place measure changed: Salon: temperature 23 °C" in logFile.read()
