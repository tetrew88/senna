"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.monitors.protocolMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testProtocols import *

class Test_protocolMonitor_u(ProtocolManagersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitor

            heritage:
                ProtocolManagersTests
                CommonClassTests_u

            test list:
                creation
                properties
                set protocol manager
                connection lost, then started again
                start failed
                alert given one time
                retry delay
                protocols never started: stopped, disabled, removed
                protocol stopped during a check
                start and stop
                error during a check
                event classes and text
                update and trans type
    """

    coreClass = ProtocolMonitor

    def setUp(self):
        ProtocolManagersTests.setUp(self)
        self.protocolManager = self.create_manager_with_protocol()
        assert self.protocolManager.activate_protocol(self.protocol.uuid) == True
        self.monitorEvents = []
        self.monitor = ProtocolMonitor(monitorName="protocols", monitorInterval=60, readOnly=False)
        self.instance = self.monitor
        self.monitor.on_event = self.monitorEvents.append
        assert self.monitor.set_protocol_manager(self.protocolManager) == True

        # clock of the tests, only for the class ProtocolMonitor
        self.currentTime = 1000.0
        clock = mock.patch("classes.monitors.protocolMonitor.time", mock.Mock(monotonic=lambda: self.currentTime))
        clock.start()
        self.addCleanup(clock.stop)

    def get_monitor_events(self):
        """
            method used for get the names of the events of the monitor, then forget them
        """
        names = [type(event).__name__ for event in self.monitorEvents]
        self.monitorEvents.clear()

        return names

    def unplug(self):
        """
            method used for remove the USB key: the connection is lost and the next starts fail
        """
        self.protocol.hardwareAnswer = False
        assert self.protocol.lose_connection("unplugged") == True

    def test_creation(self):
        assert self.monitor.isConform == True
        assert isinstance(self.monitor, Monitor) == True
        assert (self.monitor.protocolRetryInterval, self.monitor.protocolMaxRetryInterval) == (10.0, 300.0)

        for parameters in [{"monitorName": 1}, {"protocolRetryInterval": 0}, {"protocolRetryInterval": "10"}, {"protocolMaxRetryInterval": -1}]:
            with self.assertRaises(TypeError):
                ProtocolMonitor(**parameters)

    def test_properties(self):
        assert self.monitor.protocolManager is self.protocolManager
        assert self.monitor.check() == True
        assert (self.monitor.monitorProtocolCount, self.monitor.monitorStartedProtocolCount) == (1, 1)
        assert "monitorStartedProtocolCount: 1" in str(self.monitor)

        for name in ["protocolManager", "monitorProtocolCount", "monitorStartedProtocolCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

        for name in ["protocolRetryInterval", "protocolMaxRetryInterval"]:
            setattr(self.monitor, name, 5)
            assert getattr(self.monitor, name) == 5.0

            with self.assertRaises(TypeError):
                setattr(self.monitor, name, 0)

            with self.assertRaises(PermissionError):
                setattr(ProtocolMonitor(), name, 5)

            setattr(self.monitor, "_" + name, "bad")
            assert self.monitor.isConform == False
            assert (str(self.monitor), self.monitor.to_dict()) == ("class not conform", {})
            setattr(self.monitor, "_" + name, 5.0)

        self.monitor._monitorName = 1
        assert self.monitor.check_attributes_conformity() == False

    def test_set_protocol_manager(self):
        assert self.monitor.check() == True
        assert self.monitor.set_protocol_manager("not_a_manager") == ProtocolMonitor().set_protocol_manager(self.protocolManager) == False
        assert self.monitor.monitorProtocolCount == 1
        assert self.monitor.set_protocol_manager(self.protocolManager) == True
        assert self.monitor.monitorProtocolCount == 0
        assert ProtocolMonitor(readOnly=False).check() == False

    def test_connection_lost(self):
        self.unplug()
        assert self.monitor.check() == False
        assert (self.monitor.monitorProtocolCount, self.monitor.monitorStartedProtocolCount) == (1, 0)

        # too early for a new try
        self.protocol.hardwareAnswer = True
        self.currentTime += 9
        assert self.monitor.check() == self.protocol.protocolIsStarted == False

        self.currentTime += 1
        assert self.monitor.check() == self.protocol.protocolIsStarted == True
        assert self.monitor.monitorStartedProtocolCount == 1
        assert self.monitorEvents[0].targetProtocolName == "zwave"
        assert self.monitorEvents[0].extraData == {"attemptsCount": 2, "waitDuration": 10.0}
        assert self.get_monitor_events() == ["ProtocolReconnected"]

    def test_start_failed(self):
        assert self.protocol.stop() == True
        self.protocol.hardwareAnswer = ValueError("valeur-secrete")
        assert self.protocolManager.start_protocol(self.protocol.uuid) == self.monitor.check() == False
        self.protocol.hardwareAnswer = True
        self.currentTime += 10
        assert self.monitor.check() == True
        assert self.get_monitor_events() == ["ProtocolReconnected"]

    def test_alert_given_one_time(self):
        self.unplug()

        for number in range(6):
            assert self.monitor.check() == False
            self.currentTime += 300

        assert self.monitorEvents[0].extraData == {"attemptsCount": 3, "waitDuration": 600.0}
        assert self.get_monitor_events() == ["FailedReconnectProtocol"]

        self.protocol.hardwareAnswer = True
        assert self.monitor.check() == True
        assert self.get_monitor_events() == ["ProtocolReconnected"]

        # a new failure gives a new alert
        self.unplug()

        for number in range(3):
            assert self.monitor.check() == False
            self.currentTime += 300

        assert self.get_monitor_events() == ["FailedReconnectProtocol"]

    def test_get_retry_delay(self):
        assert [self.monitor.get_retry_delay(self.protocol, count) for count in [1, 2, 3, 5, 6, 100000]] == [10, 20, 40, 160, 300, 300]
        self.monitor.protocolRetryInterval = 500
        assert self.monitor.get_retry_delay(self.protocol, 1) == 300

    def test_protocols_never_started(self):
        # stopped by the user
        self.unplug()
        assert self.monitor.check() == False
        self.protocol.hardwareAnswer = True
        assert self.protocolManager.stop_protocol(self.protocol.uuid) == True
        self.currentTime += 300
        assert self.monitor.check() == True
        assert (self.protocol.protocolIsStarted, self.monitor._waitingProtocols) == (False, {})
        assert (self.monitor.monitorProtocolCount, self.monitor.monitorStartedProtocolCount) == (1, 0)

        # its start failed, then the user stops it
        self.protocol.hardwareAnswer = False
        assert self.protocolManager.start_protocol(self.protocol.uuid) == False
        assert self.protocol.protocolNeedsStart == self.protocolManager.stop_protocol(self.protocol.uuid) == True
        self.protocol.hardwareAnswer = True
        assert self.monitor.check() == True
        assert self.protocol.protocolIsStarted == False

        # disabled, then removed
        assert self.protocolManager.start_protocol(self.protocol.uuid) == True
        self.unplug()
        self.protocol.hardwareAnswer = True
        assert self.protocolManager.disable_protocol(self.protocol.uuid) == self.monitor.check() == True
        assert self.protocol.protocolIsStarted == False
        assert self.protocolManager.remove_protocol(self.protocol.uuid) == self.monitor.check() == True
        assert (self.monitor.monitorProtocolCount, self.get_monitor_events()) == (0, [])

    def test_protocol_stopped_during_a_check(self):
        other = FakeProtocol(protocolName="bluetooth", isActive=True, readOnly=False)
        assert self.protocolManager.add_protocol(other) == True
        self.unplug()
        other.hardwareAnswer = False
        assert self.protocolManager.start_protocol(other.uuid) == False
        other.hardwareAnswer = self.protocol.hardwareAnswer = True
        protocols = [self.protocol, other]
        startedUuids = []

        def start_and_stop_the_other(protocolUuid):
            startedUuids.append(protocolUuid)
            assert [protocol.stop() for protocol in protocols if protocol.uuid != protocolUuid] == [True]

            return False

        with mock.patch.object(self.protocolManager, "start_protocol", side_effect=start_and_stop_the_other):
            assert self.monitor.check() == False

        # the user stopped the second one while the first one was starting: it stays stopped
        assert len(startedUuids) == 1

    def test_start_and_stop(self):
        assert self.monitor.start() == self.monitor.stop() == True
        assert self.get_monitor_events() == ["ProtocolMonitorStarted", "ProtocolMonitorStopped"]

    def test_error_during_a_check(self):
        with mock.patch.object(self.protocolManager, "get_active_protocols", side_effect=ValueError("valeur-secrete")):
            assert self.monitor.check() == False
        assert self.monitorEvents[0].subEvent == "ValueError"
        assert self.get_monitor_events() == ["FailedCheckProtocols"]

    def test_event_classes_and_text(self):
        assert Monitor().get_event_classes().keys() <= self.monitor.get_event_classes().keys()

        for eventClass in self.monitor.get_event_classes().values():
            assert "Protocol" in eventClass.__name__

        self.unplug()
        self.protocol.hardwareAnswer = True
        assert self.monitor.check() == self.monitor.start() == self.monitor.stop() == True
        assert self.monitor.get_event_text(self.monitorEvents[0]) == "protocol reconnected: zwave"
        assert self.monitor.get_event_text(self.monitorEvents[1]) == "protocol monitor started"

    def test_update_and_trans_type(self):
        assert self.monitor.update({"protocolRetryInterval": 2, "protocolMaxRetryInterval": 30, "monitorName": "keys", "unknown": 1}) == True
        assert self.monitor.update({"unknown": 1}) == self.monitor.update("bad") == ProtocolMonitor().update({"monitorName": "keys"}) == False

        with mock.patch.object(Monitor, "to_dict", return_value=False):
            assert self.monitor.to_dict() == {}

        data = self.monitor.to_dict()
        assert (data["protocolRetryInterval"], data["protocolMaxRetryInterval"], data["monitorName"]) == (2.0, 30.0, "keys")
        copy = ProtocolMonitor(readOnly=False)
        assert copy.from_dict(data) == True
        assert (copy.protocolRetryInterval, copy.protocolMaxRetryInterval, copy.monitorName) == (2.0, 30.0, "keys")

        # a bad data changes nothing
        assert copy.from_dict({**data, "protocolRetryInterval": 5, "protocolMaxRetryInterval": 0}) == False
        assert copy.from_dict({**data, "protocolRetryInterval": 5, "monitorName": 1}) == copy.from_dict("bad") == ProtocolMonitor().from_dict(data) == False
        assert copy.protocolRetryInterval == 2.0
