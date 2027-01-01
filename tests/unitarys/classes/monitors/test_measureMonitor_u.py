"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.monitors.measureMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testMeasureHistories import *
from tests.commons.testHelpers.testPlaces import *

class Test_measureMonitor_u(MeasureHistoriesTests, PlacesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitor

            heritage:
                MeasureHistoriesTests
                PlacesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                properties
                set managers
                record
                sensors which are ignored
                units
                parts of a device
                measure chosen by a mod
                record which fails
                error on a device
                start and stop
                event classes
    """

    coreClass = MeasureMonitor

    def setUp(self):
        MeasureHistoriesTests.setUp(self)
        self.deviceManager = self.create_device_manager()
        self.sensor = self.create_measure_sensor("temperature", 20, "roomId")
        assert self.deviceManager.add_device(self.sensor) == True
        self.instance = MeasureMonitor(monitorName="measures", readOnly=False)
        self.instance.on_event = self.receivedEvents.append
        assert self.instance.set_device_manager(self.deviceManager) == self.instance.set_history_manager(self.manager) == True

    def test_creation(self):
        assert (self.instance.isConform, MeasureMonitor().monitorInterval) == (True, MEASURE_MONITOR_INTERVAL)

        with self.assertRaises(TypeError):
            MeasureMonitor(monitorName=1)

    def test_properties(self):
        assert (self.instance.deviceManager, self.instance.historyManager) == (self.deviceManager, self.manager)
        assert (self.instance.monitorSensorCount, self.instance.monitorMeasureCount) == (0, 0)
        assert self.instance.check() == True
        assert (self.instance.monitorSensorCount, self.instance.monitorMeasureCount) == (1, 1)
        assert "monitorMeasureCount: 1" in str(self.instance)

        for name in ["deviceManager", "historyManager", "monitorSensorCount", "monitorMeasureCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 1)

        self.instance._monitorName = 1
        assert str(self.instance) == "class not conform"

    def test_set_managers(self):
        assert self.instance.set_device_manager(self.manager) == MeasureMonitor().set_device_manager(self.deviceManager) == False
        assert self.instance.set_history_manager(self.deviceManager) == MeasureMonitor().set_history_manager(self.manager) == False

        # a manager is missing
        monitor = MeasureMonitor(readOnly=False)
        assert (monitor.check(), monitor.set_device_manager(self.deviceManager), monitor.check()) == (False, True, False)

    def test_record(self):
        assert self.instance.check() == True
        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 22)
        assert self.instance.check() == True
        history = self.manager.get_history(self.sensor.uuid, "temperature")
        assert (history.get_minimum(), history.get_maximum(), history.measureHistorySourceName, history.measureHistoryUnit) == (20, 22, "sensor", "°C")
        assert self.manager.get_place_history("roomId", "temperature").get_maximum() == 22

    def test_sensors_which_are_ignored(self):
        # a sensor which does not answer, a disabled one, one without value, and a detector
        sensors = [self.create_measure_sensor("humidity", 50, isReachable=False), self.create_measure_sensor("humidity", 50), self.create_measure_sensor("humidity"), self.create_binary_sensor("motion", True)]
        sensors[1].isActive = False

        for sensor in sensors:
            assert self.deviceManager.add_device(sensor) == True

        assert (self.instance.check(), self.instance.monitorSensorCount, self.instance.monitorMeasureCount) == (True, 1, 1)

        # lost: a hole in the curve, never the old value
        self.deviceManager.set_device_unreachable(self.sensor.uuid)
        assert (self.instance.check(), self.instance.monitorMeasureCount) == (True, 0)

    def test_units(self):
        self.sensor.get_basic_value().homeAutomationDeviceNumberValueUnit = "°F"
        self.deviceManager.update_device(self.sensor.uuid, self.sensor.to_dict())
        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 68)
        assert self.instance.check() == True
        history = self.manager.get_history(self.sensor.uuid, "temperature")
        assert (history.measureHistoryUnit, round(history.get_maximum(), 3)) == ("°C", 20)

    def test_parts_of_a_device(self):
        parts = [self.create_measure_sensor("humidity", 50, "", ""), self.create_measure_sensor("luminosity", 10, "kitchenId", "light")]
        device = MultiDevice(homeAutomationDeviceName="multi", homeAutomationDevicePlaceId="roomId", multiDeviceParts=parts, readOnly=False)
        assert device.set_reachable() == self.deviceManager.add_device(device) == True
        assert (self.instance.check(), self.instance.monitorSensorCount) == (True, 3)
        # a part without place and without name uses the ones of its device
        assert self.manager.get_place_measures("roomId") == ["humidity", "temperature"]
        assert self.manager.get_place_measures("kitchenId") == ["luminosity"]
        assert sorted(history.measureHistorySourceName for history in self.manager.get_histories()) == ["light", "multi", "sensor"]

    def test_measure_chosen_by_a_mod(self):
        with mock.patch.object(self.instance, "is_recorded", return_value=False):
            assert (self.instance.check(), self.instance.monitorMeasureCount) == (True, 0)

    def test_record_which_fails(self):
        with mock.patch.object(self.manager, "record_measure", return_value=False):
            assert (self.instance.check(), self.instance.monitorSensorCount) == (False, 0)

    def test_error_on_a_device(self):
        assert self.deviceManager.add_device(self.create_measure_sensor("humidity", 50, "roomId", "other")) == True
        recordSensor = self.instance.record_sensor
        self.receivedEvents.clear()

        def record_sensor(sensor, device):
            if device.homeAutomationDeviceName == "sensor":
                raise RuntimeError("secret")

            return recordSensor(sensor, device)

        with mock.patch.object(self.instance, "record_sensor", side_effect=record_sensor):
            assert (self.instance.check(), self.instance.monitorMeasureCount) == (False, 1)

        assert "sensor: RuntimeError" in [event.subEvent for event in self.receivedEvents]
        assert sorted(self.get_events_names()) == ["FailedCheckMeasures", "MeasureHistoryRegistered"]

    def test_start_and_stop(self):
        assert self.instance.start() == True
        assert self.instance.stop() == True
        # the last measures are written
        assert (self.manager.waitingPointsCount, len(self.manager._elementStorage.read_elements())) == (0, 1)
        assert self.instance.stop() == False
        names = self.get_events_names()
        assert (names[0], names[-1], "MeasureHistorySaved" in names) == ("MeasureMonitorStarted", "MeasureHistorySaved", True)

    def test_event_classes(self):
        assert sorted(self.instance.get_event_classes()) == ["failedCheck", "failedStart", "failedStop", "started", "stopped"]
