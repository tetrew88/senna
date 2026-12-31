"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.monitors.placeMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeMonitor_u(PlacesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitor

            heritage:
                PlacesTests
                CommonClassTests_u

            test list:
                creation
                properties
                set managers
                first check
                measures
                small changes
                change of unit
                detections
                removed sensor
                places
                places not available
                error on a place
                request check
                start and stop
                get event classes
                event text
    """

    coreClass = PlaceMonitor

    def setUp(self):
        PlacesTests.setUp(self)
        self.manager = self.create_manager()
        self.manager.on_event = lambda event: None
        self.deviceManager = self.create_device_manager()
        self.sensor = self.create_measure_sensor("temperature", 20, self.room.placeId)
        self.motion = self.create_binary_sensor("motion", False, self.room.placeId)
        assert self.deviceManager.add_device(self.sensor) == self.deviceManager.add_device(self.motion) == True

        self.monitor = PlaceMonitor(monitorName="places", monitorInterval=60, readOnly=False)
        self.instance = self.monitor
        self.monitor.on_event = self.receivedEvents.append
        assert self.monitor.set_domicile_manager(self.manager) == self.monitor.set_device_manager(self.deviceManager) == True

    def check(self):
        """
            method used for do a check and get its events

                return:
                    list(tuple) ([(class of the event, name of the place, type, old value, new value)])
        """
        self.receivedEvents.clear()
        self.monitor.check()

        return [(type(event).__name__, event.targetPlaceName, event.placeAttributeName, event.placeOldValue, event.placeNewValue) for event in self.receivedEvents]

    def test_creation(self):
        assert self.monitor.isConform == True
        assert isinstance(self.monitor, Monitor) == True

        with self.assertRaises(TypeError):
            PlaceMonitor(monitorName=1)

    def test_properties(self):
        assert (self.monitor.domicileManager, self.monitor.deviceManager) == (self.manager, self.deviceManager)
        assert (self.monitor.monitorSensorCount, self.monitor.monitorPlaceCount, self.monitor.get_watched_places()) == (0, 0, [])
        assert self.monitor.check() == True
        assert (self.monitor.monitorSensorCount, self.monitor.monitorPlaceCount) == (2, 2)
        assert [place.placeName for place in self.monitor.get_watched_places()] == ["Salon", "Jardin"]
        assert "monitorSensorCount: 2" in str(self.monitor)

        for name in ["domicileManager", "deviceManager", "monitorSensorCount", "monitorPlaceCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

        self.monitor._monitorName = 1
        assert str(self.monitor) == "class not conform"

    def test_set_managers(self):
        assert self.monitor.check() == True
        assert self.monitor.set_domicile_manager("not_a_manager") == PlaceMonitor().set_domicile_manager(self.manager) == False
        assert self.monitor.set_device_manager(self.manager) == PlaceMonitor().set_device_manager(self.deviceManager) == False
        assert self.monitor.monitorPlaceCount == 2
        assert self.monitor.set_device_manager(self.deviceManager) == True
        assert self.monitor.monitorPlaceCount == 0

        # a manager is missing
        monitor = PlaceMonitor(readOnly=False)
        assert monitor.set_domicile_manager(self.manager) == True
        assert monitor.check() == False

    def test_first_check(self):
        placeId = self.room.placeId
        assert self.monitor.get_place_measures(placeId) == self.monitor.get_place_detections(placeId) == {}
        assert self.check() == self.check() == []
        assert self.monitor.get_place_measures(placeId) == self.deviceManager.get_place_measures(placeId) != {}
        assert self.monitor.get_place_detections(placeId) == self.deviceManager.get_place_detections(placeId) != {}
        assert self.monitor.get_place_measures(self.exterior.placeId) == self.monitor.get_place_measures("unknown") == {}

    def test_measures(self):
        self.check()
        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 21.5)
        assert self.check() == [("PlaceMeasureChanged", "Salon", "temperature", "20", "21.5")]
        assert self.receivedEvents[0].extraData == {"unit": "°C", "sensorsCount": 1, "answeringSensorsCount": 1}
        assert self.receivedEvents[0].targetClassUuid == self.room.placeId

        # lost: signaled only one time
        self.deviceManager.set_device_unreachable(self.sensor.uuid)
        assert self.check() == [("PlaceMeasureLost", "Salon", "temperature", "21.5", "")]
        assert self.receivedEvents[0].extraData == {"unit": "°C", "sensorsCount": 1, "answeringSensorsCount": 0}
        assert self.check() == []

        # it answers again, with the same value
        self.deviceManager.set_device_reachable(self.sensor.uuid)
        assert self.check() == [("PlaceMeasureChanged", "Salon", "temperature", "", "21.5")]

        # a sensor whose first value comes after the first check
        humidity = self.create_measure_sensor("humidity", None, self.exterior.placeId)
        self.deviceManager.add_device(humidity)
        assert self.check() == []
        self.deviceManager.confirm_value(humidity.uuid, "measure", 80)
        assert self.check() == [("PlaceMeasureChanged", "Jardin", "humidity", "", "80")]

    def test_small_changes(self):
        self.check()
        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 20.06)
        assert self.check() == []

        # a slow change is signaled when it is big enough since the last event
        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 20.1)
        assert self.check() == [("PlaceMeasureChanged", "Salon", "temperature", "20", "20.1")]

        for measure in [20.2, 20.3, 20.4]:
            self.deviceManager.confirm_value(self.sensor.uuid, "measure", measure)
            assert len(self.check()) == 1

        # a mod which wants all the changes, but never the same value two times
        with mock.patch.object(self.monitor, "get_measure_step", return_value=0):
            self.deviceManager.confirm_value(self.sensor.uuid, "measure", 20.41)
            assert len(self.check()) == 1
            assert self.check() == []

        assert self.monitor.get_measure_step(self.room, "noise") == 0

    def test_change_of_unit(self):
        light = self.create_measure_sensor("luminosity", 50, self.room.placeId)
        light.get_basic_value().homeAutomationDeviceNumberValueUnit = "%"
        self.deviceManager.add_device(light)
        self.check()
        light.get_basic_value().homeAutomationDeviceNumberValueUnit = "lx"
        assert self.check() == [("PlaceMeasureChanged", "Salon", "luminosity", "50", "50")]

    def test_detections(self):
        self.check()
        self.deviceManager.confirm_value(self.motion.uuid, "detected", True)
        assert self.check() == [("PlaceDetectionStarted", "Salon", "motion", "False", "True")]
        assert self.receivedEvents[0].extraData == {"sensorsCount": 1, "answeringSensorsCount": 1}
        assert self.check() == []

        self.deviceManager.set_device_unreachable(self.motion.uuid)
        assert self.check() == [("PlaceDetectionLost", "Salon", "motion", "True", "")]
        assert self.check() == []

        self.deviceManager.confirm_value(self.motion.uuid, "detected", False)
        assert self.check() == [("PlaceDetectionEnded", "Salon", "motion", "", "False")]

        # first answers of new sensors: only a detection is signaled
        window = self.create_binary_sensor("window", None, self.room.placeId)
        leak = self.create_binary_sensor("leak", None, self.room.placeId)
        self.deviceManager.add_device(window)
        self.deviceManager.add_device(leak)
        assert self.check() == []
        self.deviceManager.confirm_value(window.uuid, "detected", False)
        self.deviceManager.confirm_value(leak.uuid, "detected", True)
        assert self.check() == [("PlaceDetectionStarted", "Salon", "leak", "", "True")]

    def test_removed_sensor(self):
        self.check()
        self.deviceManager.update_device(self.sensor.uuid, {"homeAutomationDevicePlaceId": self.exterior.placeId})
        self.deviceManager.remove_device(self.motion.uuid)
        assert self.check() == [("PlaceMeasureLost", "Salon", "temperature", "20", ""), ("PlaceDetectionLost", "Salon", "motion", "False", ""), ("PlaceMeasureChanged", "Jardin", "temperature", "", "20")]
        assert self.receivedEvents[0].extraData == {"unit": "°C", "sensorsCount": 0, "answeringSensorsCount": 0}
        assert self.check() == []

    def test_places(self):
        self.check()

        # a new name, a new place and a removed place
        self.room.placeName = "Sejour"
        assert self.manager.update_place(self.room) == self.manager.remove_place(self.exterior.placeId) == True
        assert self.manager.add_place(self.domicileId, Room(placeName="Bureau")) == True
        assert self.check() == []
        assert [place.placeName for place in self.monitor.get_watched_places()] == ["Sejour", "Bureau"]
        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 25)
        assert self.check() == [("PlaceMeasureChanged", "Sejour", "temperature", "20", "25")]

    def test_places_not_available(self):
        assert self.monitor.check() == True
        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 25)

        # the known places are still watched
        with mock.patch.object(self.manager, "read_domiciles", return_value=None):
            assert self.monitor.check() == self.monitor.check() == False
            assert self.get_events_names() == ["FailedCheckPlaces", "PlaceMeasureChanged"]

        assert self.monitor.check() == True
        assert self.get_events_names() == []

    def test_error_on_a_place(self):
        self.check()
        checkPlace = self.monitor.check_place

        def check_place(watched, devices):
            if watched["place"].placeName == "Jardin":
                raise ValueError("valeur-secrete")
            checkPlace(watched, devices)

        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 25)

        with mock.patch.object(self.monitor, "check_place", side_effect=check_place):
            assert self.monitor.check() == False

        assert self.receivedEvents[1].subEvent == "Jardin: ValueError"
        assert self.get_events_names() == ["PlaceMeasureChanged", "FailedCheckPlaces"]

    def test_request_check(self):
        assert self.monitor.request_check() == False
        checked = threading.Event()
        assert self.monitor.start() == True
        self.addCleanup(self.monitor.stop)

        with mock.patch.object(self.monitor, "execute_check", side_effect=lambda: checked.set()):
            assert self.monitor.request_check() == True
            # without the request, the next check would be in 60 seconds
            assert checked.wait(20) == True

    def test_start_and_stop(self):
        assert self.monitor.stop() == False
        assert self.monitor.start() == True
        assert self.monitor.stop(-1) == False
        assert self.monitor.monitorIsRunning == True
        # the monitor does not wait for the end of its interval
        assert self.monitor.stop() == True
        assert self.monitor.monitorIsRunning == False
        assert self.get_events_names() == ["PlaceMonitorStarted", "PlaceMonitorStopped"]

    def test_get_event_classes(self):
        assert sorted(self.monitor.get_event_classes().keys()) == ["failedCheck", "failedStart", "failedStop", "started", "stopped"]

    def test_event_text(self):
        self.check()
        self.deviceManager.confirm_value(self.sensor.uuid, "measure", 21.5)
        self.deviceManager.confirm_value(self.motion.uuid, "detected", True)
        self.check()
        assert [self.monitor.get_event_text(event) for event in self.receivedEvents] == ["place measure changed: Salon: temperature 21.5 °C", "place detection started: Salon: motion"]
        assert self.monitor.get_event_text(Event(event="other", subEvent="detail")) == "other: detail"
