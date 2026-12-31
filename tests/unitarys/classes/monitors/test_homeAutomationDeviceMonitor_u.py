"""extra import"""
import math
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedCheckHomeAutomationDevices import FailedCheckHomeAutomationDevices
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStarted import HomeAutomationDeviceMonitorStarted
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStopped import HomeAutomationDeviceMonitorStopped
from classes.monitors import homeAutomationDeviceMonitor as monitorModule
from globalValues import BUTTON_SHORT_PRESS
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import Relay
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.protocolDevices.zwaveDevice import ZwaveDevice
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.remoteController import RemoteController
from classes.monitors.homeAutomationDeviceMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testDevices import *

class Test_homeAutomationDeviceMonitor_u(DevicesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitor

            heritage:
                DevicesTests
                CommonClassTests_u

            attributes:
                manager: manager of the watched devices: a lamp and a relay which answer
                monitor: class to test, the checks are done by the tests: it is not started in the background
                now: hour of the monitor, changed by the tests
                events: events received by the on_event of the monitor

            test list (in addition to the inherited tests):
                class conformity
                creation
                properties
                set_device_manager
                monitor without manager
                first check
                first answer
                device which does not answer anymore
                silent device
                request not confirmed
                other request
                removed and disabled devices
                limits of a mod
                error during a check
                get_event_classes
                start and stop
                event text
                update
                to_dict and from_dict
                __str__
    """

    coreClass = HomeAutomationDeviceMonitor

    def setUp(self):
        DevicesTests.setUp(self)
        self.now = 1000.0
        patch = mock.patch.object(monitorModule.time, "monotonic", side_effect=lambda: self.now)
        patch.start()
        self.addCleanup(patch.stop)

        self.manager = self.create_domicile()
        self.monitor = HomeAutomationDeviceMonitor(monitorName="testMonitor", monitorInterval=60, deviceAnswerLimit=30, deviceSilenceLimit=3600, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        assert self.monitor.set_device_manager(self.manager) == True
        self.events = []
        self.monitor.on_event = self.events.append

    def check(self, duration: float = 0):
        """
            method used for do a check after a duration, and get its new events

                return:
                    list of tuple (class of the event, name of the device)
        """
        self.now += duration
        self.events.clear()
        self.monitor.check()

        return [(type(event), event.targetHomeAutomationDeviceName) for event in self.events]

    def test_class_conformity(self):
        assert isinstance(self.monitor, Monitor) == True

    def test_creation(self):
        monitor = HomeAutomationDeviceMonitor()
        assert monitor.deviceManager is None
        assert (monitor.deviceAnswerLimit, monitor.deviceSilenceLimit, monitor.monitorDeviceCount, monitor.monitorReachableDeviceCount) == (HOME_AUTOMATION_ANSWER_LIMIT, HOME_AUTOMATION_SILENCE_LIMIT, 0, 0)

        for values in [{"monitorName": 1}, {"deviceAnswerLimit": 0}, {"deviceSilenceLimit": True}]:
            with self.assertRaises(TypeError):
                HomeAutomationDeviceMonitor(**values)

    def test_properties(self):
        assert self.monitor.deviceManager is self.manager

        for name in ["deviceManager", "monitorDeviceCount", "monitorReachableDeviceCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

        for name in ["deviceAnswerLimit", "deviceSilenceLimit"]:
            setattr(self.monitor, name, 5)
            assert (getattr(self.monitor, name), type(getattr(self.monitor, name))) == (5.0, float)

            for value in [0, -1, "5", None, True]:
                with self.assertRaises(TypeError):
                    setattr(self.monitor, name, value)

            with self.assertRaises(PermissionError):
                setattr(HomeAutomationDeviceMonitor(), name, 5)

            for value in [5, 0.0, "5"]:
                monitor = HomeAutomationDeviceMonitor(readOnly=False)
                setattr(monitor, f"_{name}", value)
                assert (getattr(monitor, f"check_{name}_conformity")(), monitor.isConform) == (False, False)

    def test_set_device_manager(self):
        self.check()
        assert self.monitor.monitorDeviceCount == 2
        assert self.monitor.set_device_manager(None) == False
        assert self.monitor.monitorDeviceCount == 2

        # the devices of the previous manager are forgotten
        assert self.monitor.set_device_manager(HomeAutomationDeviceManager()) == True
        assert self.monitor.monitorDeviceCount == 0
        assert HomeAutomationDeviceMonitor().set_device_manager(self.manager) == False

    def test_monitor_without_manager(self):
        monitor = HomeAutomationDeviceMonitor(readOnly=False)
        assert monitor.check() == False
        assert (monitor.get_unreachable_devices(), monitor.get_device_state("unknown")) == ([], "")

    def test_first_check(self):
        assert self.check() == []
        assert self.monitor.check() == True
        assert (self.monitor.monitorDeviceCount, self.monitor.monitorReachableDeviceCount) == (2, 2)
        assert self.monitor.get_device_state(self.lamp.uuid) == HOME_AUTOMATION_DEVICE_REACHABLE

    def test_first_answer(self):
        # after a restart: the devices did not answer yet
        self.manager.load_devices()
        assert self.check() == []
        assert self.monitor.check() == True
        assert self.monitor.get_device_state(self.lamp.uuid) == HOME_AUTOMATION_DEVICE_UNKNOWN

        # only the lamp answers in time
        self.manager.set_device_reachable(self.lamp.uuid)
        assert self.check(20) == []
        assert self.check(11) == [(HomeAutomationDeviceUnreachable, "Door")]
        assert self.monitor.check() == False
        assert [device.uuid for device in self.monitor.get_unreachable_devices()] == [self.relay.uuid]

    def test_device_which_does_not_answer_anymore(self):
        self.check()
        self.manager.set_device_unreachable(self.lamp.uuid)
        assert self.check() == [(HomeAutomationDeviceUnreachable, "lamp")]
        assert (self.monitor.monitorReachableDeviceCount, self.monitor.get_unreachable_devices()) == (1, [self.lamp])

        # signaled only one time
        assert self.check() == []
        assert self.monitor.check() == False
        self.manager.set_device_reachable(self.lamp.uuid)
        assert self.check() == [(HomeAutomationDeviceReachable, "lamp")]
        assert self.monitor.check() == True

    def test_silent_device(self):
        self.check()
        self.manager.set_device_reachable(self.relay.uuid)
        assert self.check(3600) == []
        assert self.check(1) == [(HomeAutomationDeviceUnreachable, "lamp")]
        assert self.events[0].subEvent == "no sign for 3601 s"

        # the monitor only signals: the device does not change
        assert self.lamp.homeAutomationDeviceIsReachable == True
        self.manager.confirm_value(self.lamp.uuid, "brightness", 20)
        assert self.check() == [(HomeAutomationDeviceReachable, "lamp")]

    def test_request_not_confirmed(self):
        self.manager.confirm_value(self.lamp.uuid, "brightness", 20)
        self.manager.request_value(self.lamp.uuid, "brightness", 50)
        assert self.check() == self.check(30) == []
        assert self.check(1) == [(HomeAutomationDeviceValueRequestExpired, "lamp")]
        event = self.events[0]
        assert (event.targetHomeAutomationDeviceValueKey, event.oldValue, event.newValue, event.targetHomeAutomationDeviceUuid) == ("brightness", 20, 50, self.lamp.uuid)

        # signaled only one time, and still asked: the program decides
        assert self.check(100) == []
        assert self.monitor.check() == False
        assert self.lamp.get_waiting_values() != []
        self.manager.confirm_value(self.lamp.uuid, "brightness", 50)
        assert self.check() == []
        assert self.monitor.check() == True

    def test_other_request(self):
        self.manager.request_value(self.lamp.uuid, "brightness", 0)
        self.check()
        self.now += 25
        self.manager.request_value(self.lamp.uuid, "brightness", 50)
        self.check()

        # each request has its own duration
        assert self.check(10) == []
        assert self.check(21) == [(HomeAutomationDeviceValueRequestExpired, "lamp")]

        # the order is forgotten by the program, then asked again
        self.manager.cancel_request(self.lamp.uuid, "brightness")
        assert self.check() == []
        self.manager.request_value(self.lamp.uuid, "brightness", 50)
        assert self.check() == []
        assert self.check(31) == [(HomeAutomationDeviceValueRequestExpired, "lamp")]

    def test_removed_and_disabled_devices(self):
        self.check()
        self.manager.set_device_unreachable(self.lamp.uuid)
        self.check()
        self.manager.update_device(self.lamp.uuid, {"isActive": False})
        self.manager.remove_device(self.relay.uuid)
        assert self.check() == []
        assert self.monitor.check() == True
        assert (self.monitor.monitorDeviceCount, self.monitor.get_device_state(self.lamp.uuid)) == (0, "")

    def test_silent_remote_control(self):
        remote = RemoteController(homeAutomationDeviceName="remote", readOnly=False)
        assert self.manager.add_device(remote) == True
        self.check()
        # never seen since the start: only the others are signaled
        for uuid in [self.lamp.uuid, self.relay.uuid]:
            self.manager.set_device_reachable(uuid)
        assert self.check(31) == []
        assert self.monitor.get_device_state(remote.uuid) == HOME_AUTOMATION_DEVICE_UNKNOWN

        assert self.manager.confirm_value(remote.uuid, "button1", BUTTON_SHORT_PRESS) == True
        assert "remote" not in [name for eventClass, name in self.check(10 ** 7)]
        assert self.monitor.get_device_state(remote.uuid) == HOME_AUTOMATION_DEVICE_REACHABLE

        # the protocol knows that the remote control is broken
        self.manager.set_device_unreachable(remote.uuid)
        assert self.check() == [(HomeAutomationDeviceUnreachable, "remote")]

    def test_multi_device(self):
        relays = [Relay(homeAutomationDeviceName=name, readOnly=False) for name in ["kitchen", "hall"]]
        double = MultiDevice(multiDeviceParts=relays, homeAutomationDeviceName="double relay", readOnly=False)
        assert self.manager.add_device(double) == self.manager.set_device_reachable(double.uuid) == True
        self.check()

        # two parts have a value with the same key: each request is followed separately
        assert self.manager.request_value(relays[0].uuid, "on", True) == self.manager.request_value(relays[1].uuid, "on", True) == True
        self.check()
        assert self.manager.confirm_value(relays[0].uuid, "on", True) == True
        assert self.check(31) == [(HomeAutomationDeviceValueRequestExpired, "hall")]
        self.manager.cancel_request(relays[1].uuid, "on")

        # only one real device: only one alert
        self.manager.set_device_unreachable(double.uuid)
        assert self.check() == [(HomeAutomationDeviceUnreachable, "double relay")]

    def test_limits_of_the_protocol(self):
        remote = MultiDevice(multiDeviceParts=[RemoteController()], readOnly=False)
        assert self.monitor.get_silence_limit(remote) == math.inf
        assert self.monitor.get_silence_limit(MultiDevice()) == 3600

        relay = Relay(readOnly=False)
        double = MultiDevice(multiDeviceParts=[relay], readOnly=False)
        assert self.manager.add_device(double) == True
        value = relay.get_value("on")

        # always listens, wakes up regularly, only wakes up when it is used
        for isListening, interval, silenceLimit, answerLimit in [(True, 0, 3600, 30), (False, 600, 3600, 630), (False, 86400, 172830, 86430), (False, 0, math.inf, math.inf)]:
            double.homeAutomationDeviceProtocolDevice = ZwaveDevice(protocolDeviceIsListening=isListening, protocolDeviceWakeUpInterval=interval)
            assert self.monitor.get_silence_limit(double) == silenceLimit
            assert self.monitor.get_answer_limit(double, value) == self.monitor.get_answer_limit(relay, value) == answerLimit

    def test_limits_of_a_mod(self):
        class GardenMonitor(HomeAutomationDeviceMonitor):
            def get_silence_limit(self, device):
                return {"lamp": 5}.get(device.homeAutomationDeviceName, 1000)

            def get_answer_limit(self, device, value):
                return 100

        self.monitor = GardenMonitor(readOnly=False)
        self.monitor.on_event = self.events.append
        self.monitor.set_device_manager(self.manager)
        self.manager.request_value(self.relay.uuid, "open", True)
        self.check()
        assert self.check(90) == [(HomeAutomationDeviceUnreachable, "lamp")]
        assert self.check(11) == [(HomeAutomationDeviceValueRequestExpired, "Door")]

    def test_error_during_a_check(self):
        with mock.patch.object(self.relay, "get_waiting_values", side_effect=RuntimeError("valeur-secrete")):
            self.manager.set_device_unreachable(self.lamp.uuid)
            assert self.monitor.check() == False
        assert [(type(event), event.subEvent) for event in self.events] == [(FailedCheckHomeAutomationDevices, "Door: RuntimeError")]

        # the other device is checked
        assert self.monitor.get_device_state(self.lamp.uuid) == HOME_AUTOMATION_DEVICE_UNKNOWN

    def test_get_event_classes(self):
        assert self.monitor.get_event_classes().keys() == Monitor.get_event_classes(self.monitor).keys()
        assert self.monitor.get_event_classes()["failedCheck"] is FailedCheckHomeAutomationDevices

    def test_start_and_stop(self):
        self.manager.request_value(self.lamp.uuid, "brightness", 50)
        self.check()
        self.events.clear()

        # stopped for a long time: the old durations are forgotten
        self.now += 10000
        assert self.monitor.start() == True
        assert self.monitor.stop() == True
        assert [type(event) for event in self.events] == [HomeAutomationDeviceMonitorStarted, HomeAutomationDeviceMonitorStopped]

    def test_event_text(self):
        self.manager.request_value(self.lamp.uuid, "brightness", 50)
        self.check()
        self.check(3601)
        assert [self.monitor.get_event_text(event) for event in self.events] == [
            "home automation device unreachable: Door (no sign for 3601 s)",
            "home automation device unreachable: lamp (no sign for 3601 s)",
            "home automation device value request expired: lamp, brightness"
        ]
        assert self.monitor.get_event_text(HomeAutomationDeviceReachable()) == Monitor.get_event_text(self.monitor, HomeAutomationDeviceReachable())

    def test_update(self):
        assert self.monitor.update({"deviceAnswerLimit": 1, "deviceSilenceLimit": 2, "monitorName": "devices", "unknown": 1}) == True
        assert (self.monitor.deviceAnswerLimit, self.monitor.deviceSilenceLimit, self.monitor.monitorName) == (1.0, 2.0, "devices")
        assert self.monitor.update({"unknown": 1}) == self.monitor.update(None) == HomeAutomationDeviceMonitor().update({"deviceAnswerLimit": 1}) == False

    def test_to_dict_and_from_dict(self):
        self.check()
        data = self.monitor.to_dict()
        assert (data["deviceAnswerLimit"], data["deviceSilenceLimit"]) == (30.0, 3600.0)

        # the work of the monitor is not saved
        monitor = HomeAutomationDeviceMonitor.__init_from_dict__(data)
        assert (monitor.deviceAnswerLimit, monitor.deviceManager, monitor.monitorDeviceCount) == (30.0, None, 0)

        monitor = HomeAutomationDeviceMonitor(readOnly=False)
        assert monitor.from_dict({**data, "monitorName": 1}) == False
        assert monitor.from_dict({**data, "deviceSilenceLimit": 0}) == monitor.from_dict(None) == HomeAutomationDeviceMonitor().from_dict(data) == False
        assert monitor.deviceAnswerLimit == HOME_AUTOMATION_ANSWER_LIMIT
        assert monitor.from_dict(data) == True
        assert monitor.deviceSilenceLimit == 3600.0

        # error of the mother
        with mock.patch.object(Monitor, "to_dict", return_value=False):
            assert monitor.to_dict() == {}
        monitor._deviceAnswerLimit = "bad"
        assert monitor.to_dict() == {}

    def test_str(self):
        self.check()
        text = str(self.monitor)
        for line in ["deviceAnswerLimit: 30.0", "deviceSilenceLimit: 3600.0", "monitorDeviceCount: 2", "monitorReachableDeviceCount: 2"]:
            assert line in text, line
        self.monitor._monitorName = 1
        assert str(self.monitor) == NOT_CONFORM_TEXT
