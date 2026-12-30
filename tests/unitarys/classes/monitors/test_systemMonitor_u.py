"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedCheckSystem import FailedCheckSystem
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStarted import SystemMonitorStarted
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStopped import SystemMonitorStopped
from classes.monitors.systemMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testSystems import *

PERCENTAGE_NAMES = ["processorUsageLimit", "processorUsageNormalLimit", "ramUsageLimit", "ramUsageNormalLimit", "ramFullLimit",
                    "stockageUsageLimit", "stockageUsageNormalLimit", "stockageFullLimit"]
TEMPERATURE_NAMES = ["processorTemperatureLimit", "processorTemperatureNormalLimit"]
SETTING_NAMES = [*PERCENTAGE_NAMES, *TEMPERATURE_NAMES, "processorOverloadDuration"]

class Test_systemMonitor_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitor

            heritage:
                CommonClassTests_u

            attributes:
                computer: simulated computer, its values are chosen by the tests
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by on_event

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                number, percentage and temperature conformity
                properties
                check methods
                computer without problem
                last state read
                processor overloaded
                short peak of the processor
                time without check
                processor overheated
                ram almost full
                ram full
                full alert alone
                stockages almost full and full
                read only stockage
                unplugged stockage
                stockages not read
                unknown values
                unknown components
                limits
                check_value
                start_alert and end_alert
                error in a check
                error in the reading
                check of a mod
                locked monitor
                start and stop
                event text and log level
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = SystemMonitor

    def setUp(self):
        self.computer = SimulatedComputer()
        self.computer.install(self)
        self.monitor = SystemMonitor(monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        self.events = []
        self.monitor.on_event = self.events.append

    def take_event_types(self):
        """
            method used for get the types of the events received since the last call
        """
        types = [type(event) for event in self.events]
        self.events.clear()
        return types

    def test_class_conformity(self):
        assert isinstance(self.monitor, Monitor)
        assert self.monitor.classType == "SystemMonitor"
        assert self.monitor.className == "SystemMonitor"
        assert self.monitor.isConform == True

    def test_creation(self):
        monitor = SystemMonitor()
        assert monitor.readOnly == True
        assert [getattr(monitor, name) for name in SETTING_NAMES] == [90.0, 80.0, 90.0, 85.0, 99.0, 90.0, 85.0, 99.0, 75.0, 70.0, 60.0]
        assert monitor.monitorAlertCount == 0
        assert monitor.get_alerts() == {}
        assert monitor.get_system() is None
        for name in SETTING_NAMES:
            assert getattr(SystemMonitor(**{name: 42}), name) == 42.0
            assert type(getattr(SystemMonitor(**{name: 42}), name)) == float

    def test_creation_with_bad_values(self):
        for name in SETTING_NAMES:
            with self.assertRaisesRegex(TypeError, name):
                SystemMonitor(**{name: "bad"})
        with self.assertRaises(TypeError):
            SystemMonitor(monitorInterval=0)

    def test_number_conformity(self):
        for value, awaitedNumber, awaitedPercentage, awaitedTemperature in [
            (0, True, True, False), (50.5, True, True, True), (100, True, True, True), (100.1, True, False, True), (-1, True, False, False),
            (True, False, False, False), ("50", False, False, False), (None, False, False, False),
            (float("nan"), False, False, False), (float("inf"), False, False, False)
        ]:
            assert SystemMonitor.check_number_conformity(value) == awaitedNumber, value
            assert SystemMonitor.check_percentage_conformity(value) == awaitedPercentage, value
            assert SystemMonitor.check_temperature_conformity(value) == awaitedTemperature, value

    def test_properties(self):
        for name in SETTING_NAMES:
            version = self.monitor.instanceVersion
            setattr(self.monitor, name, 42)
            assert getattr(self.monitor, name) == 42.0
            assert self.monitor.instanceVersion == version + 1
            with self.assertRaisesRegex(TypeError, name):
                setattr(self.monitor, name, -1)
            assert getattr(self.monitor, name) == 42.0

        with self.assertRaises(PermissionError):
            self.monitor.monitorAlertCount = 1

        self.monitor.lock()
        for name in SETTING_NAMES:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

    def test_check_methods(self):
        for name in [*SETTING_NAMES, "monitorName"]:
            for badValue in (-1.0, 5):
                monitor = SystemMonitor()
                assert getattr(monitor, f"check_{name}_conformity")() == True
                assert monitor.check_attributes_conformity() == True
                setattr(monitor, f"_{name}", badValue)
                assert getattr(monitor, f"check_{name}_conformity")() == False
                assert monitor.check_attributes_conformity() == False

    def test_computer_without_problem(self):
        for number in range(3):
            assert self.monitor.check() == True
        assert self.events == []
        assert self.monitor.monitorAlertCount == 0

    def test_get_system(self):
        self.monitor.check()
        first = self.monitor.get_system()
        assert first.systemName == "simulated"
        assert first.readOnly == True
        assert first.systemComponents["ram"].stockageUsagePercentage == 30.0

        # the previous state is never changed
        self.computer.ramUsage = 60.0
        self.monitor.check()
        assert self.monitor.get_system() is not first
        assert first.systemComponents["ram"].stockageUsagePercentage == 30.0
        assert self.monitor.get_component("ram").stockageUsagePercentage == 60.0
        assert self.monitor.get_component("unknown") is None

        # a check used alone reads the computer the first time
        monitor = SystemMonitor()
        assert monitor.check_ram() == True
        assert monitor.get_system() is not None

    def test_processor_overloaded(self):
        self.monitor.check()
        self.computer.processorUsage = 95.0
        for clock in (1005.0, 1030.0, 1064.9):
            self.computer.clock = clock
            assert self.monitor.check() == True
        assert self.events == []

        self.computer.clock = 1065.0
        self.computer.processorUsage = 96.5
        assert self.monitor.check() == False
        event = self.events[0]
        assert [event.stateName, event.oldState, event.newState] == ["processorUsagePercentage", "95.0", "96.5"]
        assert event.targetProcessorUsagePercentage == 96.5
        assert self.monitor.get_alerts() == {PROCESSOR_USAGE_ALERT: event}
        assert self.take_event_types() == [ProcessorOverloaded]

        # only one event, also between the two limits
        for usage in (99.0, 85.0, 80.0, 91.0):
            self.computer.processorUsage = usage
            assert self.monitor.check() == False
        assert self.events == []

        self.computer.processorUsage = 79.9
        assert self.monitor.check() == True
        assert [self.events[0].oldState, self.events[0].newState] == ["91.0", "79.9"]
        assert self.take_event_types() == [ProcessorLoadNormalized]
        assert self.monitor.get_alerts() == {}

        # a new overload needs a new minute
        self.computer.processorUsage = 95.0
        assert self.monitor.check() == True
        self.computer.clock += 60
        assert self.monitor.check() == False
        assert self.take_event_types() == [ProcessorOverloaded]

    def test_processor_short_peak(self):
        for usage in (95.0, 95.0, 50.0, 95.0, 90.0, 95.0):
            self.computer.processorUsage = usage
            assert self.monitor.check() == True
            self.computer.clock += 40
        assert self.events == []

    def test_time_without_check(self):
        self.computer.processorUsage = 95.0
        assert self.monitor.check() == True

        # stopped during one hour: the overload was not seen during this time
        self.computer.clock += 3600
        stopRequest = threading.Event()
        with mock.patch.object(self.monitor, "check_temperature", side_effect=lambda: stopRequest.set()):
            self.monitor.run_checks(stopRequest)
        assert self.events == []
        assert self.monitor.monitorCheckCount == 2

    def test_processor_overheated(self):
        self.computer.temperature = 75.0
        assert self.monitor.check() == True
        self.computer.temperature = 75.5
        assert self.monitor.check() == False
        assert [self.events[0].stateName, self.events[0].oldState, self.events[0].newState] == ["processorTemperature", "75.0", "75.5"]
        assert list(self.monitor.get_alerts()) == [PROCESSOR_TEMPERATURE_ALERT]
        self.computer.temperature = 70.0
        assert self.monitor.check() == False
        self.computer.temperature = 69.9
        assert self.monitor.check() == True
        assert self.take_event_types() == [ProcessorOverheated, ProcessorTemperatureNormalized]

    def test_ram_almost_full(self):
        self.computer.ramUsage = 90.0
        assert self.monitor.check() == True
        self.computer.ramUsage = 92.0
        assert self.monitor.check() == False
        assert self.events[0].targetStockageUsagePercentage == 92.0
        assert self.events[0].subEvent == ""
        self.computer.ramUsage = 85.0
        assert self.monitor.check() == False
        self.computer.ramUsage = 84.0
        assert self.monitor.check() == True
        assert self.take_event_types() == [RamAlmostFull, RamUsageNormalized]

    def test_ram_full(self):
        self.computer.ramUsage = 99.5
        assert self.monitor.check() == False
        assert self.monitor.monitorAlertCount == 2
        assert list(self.monitor.get_alerts()) == [RAM_USAGE_ALERT, RAM_FULL_ALERT]
        assert self.take_event_types() == [RamAlmostFull, RamFullError]

        # it moves around the limit: no other event
        for usage in (95.0, 99.5):
            self.computer.ramUsage = usage
            assert self.monitor.check() == False
        assert self.events == []

        # one event for the end of the two alerts
        self.computer.ramUsage = 50.0
        assert self.monitor.check() == True
        assert self.take_event_types() == [RamUsageNormalized]
        assert self.monitor.monitorAlertCount == 0

    def test_full_alert_alone(self):
        # the first alert is disabled: the end of the second one has its event
        self.monitor.update({"ramUsageLimit": 100, "stockageUsageLimit": 100})
        self.computer.ramUsage = 100.0
        self.computer.stockages = {get_test_path("/"): 100.0}
        assert self.monitor.check() == False
        self.computer.ramUsage = 50.0
        self.computer.stockages = {get_test_path("/"): 50.0}
        assert self.monitor.check() == True
        assert self.take_event_types() == [RamFullError, SystemStockageFullError, RamUsageNormalized, SystemStockageUsageNormalized]

    def test_stockages(self):
        self.computer.stockages = {get_test_path("/"): 95.0, get_test_path("/data"): 50.0, get_test_path("/films"): 99.9}
        assert self.monitor.check() == False
        assert [(type(event), event.subEvent, event.targetFolderPath) for event in self.events] == [
            (SystemStockageAlmostFull, get_test_path("/"), get_test_path("/")), (SystemStockageAlmostFull, get_test_path("/films"), get_test_path("/films")), (SystemStockageFullError, get_test_path("/films"), get_test_path("/films"))
        ]
        assert list(self.monitor.get_alerts()) == [f"stockageUsage: {get_test_path('/')}", f"stockageUsage: {get_test_path('/films')}", f"stockageFull: {get_test_path('/films')}"]
        self.events.clear()

        # each stockage has its own alert
        self.computer.stockages = {get_test_path("/"): 95.0, get_test_path("/data"): 91.0, get_test_path("/films"): 20.0}
        assert self.monitor.check() == False
        assert [(type(event), event.subEvent) for event in self.events] == [(SystemStockageAlmostFull, get_test_path("/data")), (SystemStockageUsageNormalized, get_test_path("/films"))]
        self.events.clear()

        self.computer.stockages = {get_test_path("/"): 20.0, get_test_path("/data"): 20.0, get_test_path("/films"): 20.0}
        assert self.monitor.check() == True
        assert self.take_event_types() == [SystemStockageUsageNormalized, SystemStockageUsageNormalized]

    def test_read_only_stockage(self):
        self.computer.stockages = {get_test_path("/"): 50.0, get_test_path("/cd"): 100.0}
        self.computer.readOnlyPaths = [get_test_path("/cd")]
        assert self.monitor.check() == True
        assert [stockage.folderPath for stockage in self.monitor.get_watched_stockages()] == [get_test_path("/")]
        assert self.events == []

    def test_unplugged_stockage(self):
        self.computer.stockages = {get_test_path("/"): 50.0, get_test_path("/usb"): 99.9, get_test_path("/normal"): 20.0}
        assert self.monitor.check() == False
        assert self.take_event_types() == [SystemStockageAlmostFull, SystemStockageFullError]

        # two alerts, one event ; nothing for the stockage without alert
        self.computer.stockages = {get_test_path("/"): 50.0}
        assert self.monitor.check() == True
        assert self.events[0].subEvent == get_test_path("/usb")
        assert self.events[0].targetSystemName == "simulated"
        assert self.take_event_types() == [SystemComponentRemoved]
        assert self.monitor.get_alerts() == {}
        assert self.monitor.end_removed_stockage_alerts() == []

        # plugged again: a new alert
        self.computer.stockages = {get_test_path("/"): 50.0, get_test_path("/usb"): 95.0}
        assert self.monitor.check() == False
        assert self.events[0].oldState == ""
        assert self.take_event_types() == [SystemStockageAlmostFull]

    def test_stockages_not_read(self):
        self.computer.stockages = {get_test_path("/"): 95.0}
        assert self.monitor.check() == False
        self.events.clear()
        self.computer.stockages = {}
        self.monitor.check()
        assert self.events == []
        assert self.monitor.monitorAlertCount == 1

    def test_unknown_values(self):
        self.computer.processorUsage, self.computer.temperature, self.computer.ramUsage, self.computer.stockages = -1.0, -1.0, -1.0, {get_test_path("/"): -1.0}
        assert self.monitor.check() == True
        assert self.events == []

        # an unknown value ends nothing, and it is not written as the previous value
        self.computer.ramUsage = 95.0
        assert self.monitor.check() == False
        assert self.events[0].oldState == ""
        self.events.clear()
        self.computer.ramUsage = -1.0
        assert self.monitor.check() == False
        assert self.events == []
        self.computer.ramUsage = 20.0
        assert self.monitor.check() == True
        assert self.events[0].oldState == "95.0"

    def test_unknown_components(self):
        with mock.patch.object(self.computer, "build_system", return_value=System()):
            monitor = SystemMonitor()
            with mock.patch.object(monitor, "read_system", side_effect=lambda: setattr(monitor, "_system", System())):
                assert monitor.check() == True
        assert monitor.get_watched_stockages() == []

    def test_limits(self):
        # normal limit higher than the limit: the limit is used for both
        self.monitor.update({"ramUsageLimit": 50, "ramUsageNormalLimit": 80})
        for usage, awaited in [(50.0, True), (51.0, False), (50.0, False), (49.0, True)]:
            self.computer.ramUsage = usage
            assert self.monitor.check() == awaited, usage
        assert self.take_event_types() == [RamAlmostFull, RamUsageNormalized]

        # 100: no alert
        self.monitor.update({"ramUsageLimit": 100, "ramFullLimit": 100})
        self.computer.ramUsage = 100.0
        assert self.monitor.check() == True

    def test_check_value(self):
        assert self.monitor.check_value("fan", 10, 10, 5) == ALERT_UNCHANGED
        assert self.monitor.check_value("fan", 11, 10, 5) == ALERT_STARTED
        assert self.monitor.check_value("other", 11, 10, 5, duration=30) == ALERT_UNCHANGED
        self.computer.clock += 30
        assert self.monitor.check_value("other", 11, 10, 5, duration=30) == ALERT_STARTED
        assert self.monitor.get_alerts() == {}
        self.monitor.start_alert("fan", Event())
        assert self.monitor.check_value("fan", 11, 10, 5) == ALERT_UNCHANGED
        assert self.monitor.check_value("fan", -1, 10, 5) == ALERT_UNCHANGED
        assert self.monitor.check_value("fan", 4, 10, 5) == ALERT_ENDED

    def test_start_and_end_alert(self):
        seen = []
        event = Event(event="fan too fast")
        self.monitor.on_event = lambda event: seen.append((event, self.monitor.monitorAlertCount))
        assert self.monitor.end_alert("fan", Event()) == False
        assert self.monitor.start_alert("fan", event) == True
        assert self.monitor.start_alert("fan", Event()) == False
        assert self.monitor.get_alerts() == {"fan": event}

        # the dict given is a copy
        self.monitor.get_alerts().clear()
        assert self.monitor.monitorAlertCount == 1

        endEvent = Event(event="fan speed normalized")
        assert self.monitor.end_alert("fan", endEvent) == True
        assert seen == [(event, 1), (endEvent, 0)]
        self.monitor.start_alert("fan", event)
        assert self.monitor.end_alert("fan") == True
        assert len(seen) == 3

    def test_error_in_a_check(self):
        self.computer.stockages = {get_test_path("/"): 95.0}
        with mock.patch.object(ProcessorTool, "get_processor_temperature", side_effect=ValueError("secret text")):
            assert self.monitor.check() == False

        # the other checks are done
        assert self.events[0].subEvent == "check_temperature: ValueError"
        assert self.take_event_types() == [FailedCheckSystem, SystemStockageAlmostFull]

        # check of a mod without name
        with mock.patch.object(self.monitor, "get_checks", return_value=[mock.Mock(side_effect=OSError, spec=[])]):
            assert self.monitor.check() == False
        assert self.events[0].subEvent == "check: OSError"

    def test_error_in_the_reading(self):
        with mock.patch.object(self.monitor, "read_system", side_effect=OSError("secret text")):
            assert self.monitor.check() == False
        assert self.events[0].subEvent == "OSError"
        assert self.take_event_types() == [FailedCheckSystem]
        assert self.monitor.check() == True

    def test_check_of_a_mod(self):
        class FanMonitor(SystemMonitor):
            speed = 100

            def get_checks(self):
                return [*SystemMonitor.get_checks(self), self.check_fan]

            def check_fan(self):
                change = self.check_value("fan", self.speed, 3000, 2500)
                if change == ALERT_STARTED:
                    self.start_alert("fan", Event(event="fan too fast"))
                elif change == ALERT_ENDED:
                    self.end_alert("fan", Event(event="fan speed normalized"))
                return "fan" not in self.get_alerts()

        monitor = FanMonitor(readOnly=False)
        monitor.on_event = self.events.append
        for speed, awaited in [(100, True), (3500, False), (2700, False), (100, True)]:
            monitor.speed = speed
            assert monitor.check() == awaited
        assert [event.event for event in self.events] == ["fan too fast", "fan speed normalized"]

    def test_locked_monitor(self):
        self.monitor.lock()
        self.computer.ramUsage = 95.0
        assert self.monitor.start() == False
        assert self.monitor.update({"ramUsageLimit": 10}) == False
        assert self.monitor.from_dict(SystemMonitor().to_dict()) == False

        # the checks still work
        assert self.monitor.check() == False
        assert self.take_event_types() == [RamAlmostFull]

    def test_start_and_stop(self):
        assert self.monitor.start() == True
        assert self.monitor.start() == False
        assert self.monitor.stop() == True
        assert self.events[0].targetMonitorName == "testMonitor"
        assert self.events[0].targetMonitorAlertCount == 0
        assert self.take_event_types() == [SystemMonitorStarted, SystemMonitorStopped]
        assert sorted(self.monitor.get_event_classes()) == sorted(Monitor().get_event_classes())

    def test_event_text_and_log_level(self):
        for event, awaitedText, awaitedLevel in [
            (ProcessorOverloaded(newState="95.0"), "processor overloaded (95.0 %)", "WARNING"),
            (ProcessorOverheated(newState="80.0"), "processor overheated (80.0 °C)", "WARNING"),
            (ProcessorTemperatureNormalized(newState="60.0"), "processor temperature normalized (60.0 °C)", "INFO"),
            (ProcessorLoadNormalized(newState="10.0"), "processor load normalized (10.0 %)", "INFO"),
            (RamAlmostFull(newState="95.0"), "ram almost full (95.0 %)", "WARNING"),
            (RamFullError(stateName="stockageUsagePercentage", newState="99.5"), "ram full error (99.5 %)", "ERROR"),
            (SystemStockageAlmostFull(newState="95.0", subEvent="/"), "system stockage almost full: / (95.0 %)", "WARNING"),
            (SystemStockageUsageNormalized(newState="5.0", subEvent="/"), "system stockage usage normalized: / (5.0 %)", "INFO"),
            (ClassStateEvent(stateName="fan", newState="3"), "class state event", "INFO"),
            (Event(event="other"), "other", "INFO")
        ]:
            assert self.monitor.get_event_text(event) == awaitedText
            assert self.monitor.get_event_log_level(event) == awaitedLevel

    def test_update(self):
        assert self.monitor.update({name: 42 for name in SETTING_NAMES}) == True
        assert [getattr(self.monitor, name) for name in SETTING_NAMES] == [42.0] * len(SETTING_NAMES)
        assert self.monitor.update({"monitorName": "other", "unknown": 1}) == True
        assert self.monitor.monitorName == "other"
        assert self.monitor.update({"unknown": 1}) == False
        assert self.monitor.update("bad") == False
        with self.assertRaises(TypeError):
            self.monitor.update({"ramFullLimit": 101})

    def test_to_dict_and_from_dict(self):
        self.computer.ramUsage = 95.0
        self.monitor.check()
        values = {name: float(position + 40) for position, name in enumerate(SETTING_NAMES)}
        self.monitor.update(values)
        data = self.monitor.to_dict()
        assert {name: data[name] for name in SETTING_NAMES} == values

        # only the settings are saved
        for name in data.keys():
            assert "alert" not in name.lower() and "system" not in name.lower()

        monitor = SystemMonitor(readOnly=False)
        assert monitor.from_dict(data) == True
        assert monitor.to_dict() == data
        assert SystemMonitor.__init_from_dict__(data).monitorAlertCount == 0

        # a bad data changes nothing
        for name in SETTING_NAMES:
            before = monitor.to_dict()
            assert monitor.from_dict(data | {"ramUsageLimit": 1, name: "bad"}) == False
            assert monitor.to_dict() == before
        assert monitor.from_dict("bad") == False

    def test_refusal_of_the_mother(self):
        data = self.monitor.to_dict() | {"ramUsageLimit": 12.0}
        with mock.patch.object(Monitor, "from_dict", return_value=False):
            assert self.monitor.from_dict(data) == False
        assert self.monitor.ramUsageLimit == RAM_USAGE_LIMIT

        with mock.patch.object(Monitor, "to_dict", return_value=None):
            assert self.monitor.to_dict() == {}

        self.monitor._ramUsageLimit = "bad"
        assert self.monitor.to_dict() == {}

    def test__str__(self):
        text = str(self.monitor)
        for name in [*SETTING_NAMES, "monitorName", "monitorAlertCount"]:
            assert f"{name}: {getattr(self.monitor, name)}" in text

        self.monitor._ramUsageLimit = "bad"
        assert str(self.monitor) == NOT_CONFORM_TEXT
