"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.monitors.measureMonitor import *
from tests.commons.testHelpers.testMeasureHistories import *
from tests.commons.testHelpers.testPlaces import *

class Test_measureMonitor_s(MeasureHistoriesTests, PlacesTests, unittest.TestCase):
    """
        security testing class of the MeasureMonitor

            heritage:
                MeasureHistoriesTests
                PlacesTests

            test list:
                the measures and the text of an error are never in an event
                a value which is a secret is never recorded
    """

    def setUp(self):
        MeasureHistoriesTests.setUp(self)
        self.deviceManager = self.create_device_manager()
        self.sensor = self.create_measure_sensor("temperature", 41.875, "roomId")
        self.monitor = MeasureMonitor(monitorName="measures", readOnly=False)
        self.monitor.on_event = self.receivedEvents.append
        assert self.monitor.set_device_manager(self.deviceManager) == self.monitor.set_history_manager(self.manager) == True

    def test_security_events(self):
        assert self.deviceManager.add_device(self.sensor) == self.monitor.check() == True

        with mock.patch.object(self.monitor, "record_sensor", side_effect=RuntimeError("the code is 4812")):
            assert self.monitor.check() == False

        assert self.get_events_names_and_texts()

    def get_events_names_and_texts(self):
        for event in self.receivedEvents:
            assert "41.875" not in str(event)
            assert "4812" not in str(event)

        return len(self.receivedEvents) >= 2

    def test_security_secret(self):
        self.sensor.get_basic_value().homeAutomationDeviceValueIsSecret = True
        assert self.deviceManager.add_device(self.sensor) == True
        assert (self.monitor.check(), self.monitor.monitorMeasureCount, self.manager.get_histories()) == (True, 0, [])
