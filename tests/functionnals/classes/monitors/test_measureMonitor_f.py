"""extra import"""
import time
import unittest

"""core imports"""
from classes.monitors.measureMonitor import *
from tests.commons.testHelpers.testMeasureHistories import *
from tests.commons.testHelpers.testPlaces import *

class Test_measureMonitor_f(MeasureHistoriesTests, PlacesTests, unittest.TestCase):
    """
        functional testing class of the MeasureMonitor

            heritage:
                MeasureHistoriesTests
                PlacesTests

            test scenario:
                1. the program of a house records its sensors, a sensor is added during this time, then the program is restarted
    """

    def test_functional_house(self):
        deviceManager = self.create_device_manager()
        assert deviceManager.add_device(self.create_measure_sensor("temperature", 20, "roomId")) == True
        monitor = MeasureMonitor(monitorName="measures", monitorInterval=0.05, readOnly=False)
        assert monitor.set_device_manager(deviceManager) == monitor.set_history_manager(self.manager) == monitor.start() == True
        self.addCleanup(monitor.stop)
        assert deviceManager.add_device(self.create_measure_sensor("temperature", 24, "roomId", "second")) == True
        endTime = time.monotonic() + 10

        while monitor.monitorSensorCount < 2 and time.monotonic() < endTime:
            time.sleep(0.01)

        assert monitor.stop() == self.manager.close() == True
        history = self.create_history_manager().get_place_history("roomId", "temperature")
        assert (history.get_minimum(), history.get_maximum()) == (20, 24)
