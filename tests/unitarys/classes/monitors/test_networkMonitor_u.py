"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedCheckHosts import FailedCheckHosts
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStarted import NetworkMonitorStarted
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStopped import NetworkMonitorStopped
from classes.monitors import networkMonitor as networkMonitorModule
from classes.monitors.networkMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testHosts import *
from tests.commons.testHelpers.testDiscoveries import *

DURATION_NAMES = ["hostTimeout", "hostSlowLimit", "hostSlowNormalLimit"]
SETTING_NAMES = ["hostFailureLimit", *DURATION_NAMES]

class Test_networkMonitor_u(DiscoveryTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitor

            heritage:
                DiscoveryTests
                CommonClassTests_u

            attributes:
                network: simulated network, the answers are chosen by the tests
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by on_event

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                failure limit conformity
                properties
                check methods
                add_host and get methods
                add_host with bad values
                error in the create_host of a mod
                remove_host
                computers which answer
                computer which never answered
                computer lost then found again
                lost answers which do not follow each other
                program which does not listen
                slow computer
                slow answers which do not follow each other
                slow computer which is lost
                unknown response time
                normal limit higher than the limit
                check_host
                time without check
                error on a computer
                computer removed by on_event
                locked host
                locked monitor
                many computers
                start and stop
                event text and log level
                update
                to_dict and from_dict
                refusal of the mother
                start_discovery and stop_discovery
                failed start_discovery
                discovered programs
                discovered computers
                computer which begins to use senna
                program with two addresses
                lost computers
                locked discovered host
                error during the discovery
                discovery port not opened
                end of the discovery
                __str__
    """

    coreClass = NetworkMonitor

    def setUp(self):
        self.network = SimulatedNetwork()
        self.network.install(self)
        self.network.answers = {"192.0.2.1": 0.01, "192.0.2.2": 0.02}
        self.monitor = NetworkMonitor(monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        assert self.monitor.add_host("nas", "192.0.2.1", 445) == True
        assert self.monitor.add_host("box", "192.0.2.2", 80) == True
        self.events = []
        self.monitor.on_event = self.events.append

    def take_event_types(self):
        """
            method used for get the types of the events received since the last call
        """
        types = [type(event) for event in self.events]
        self.events.clear()
        return types

    def check_with(self, answer, address: str = "192.0.2.1"):
        """
            method used for choose the answer of a computer, then do a check
        """
        self.network.answers[address] = answer
        return self.monitor.check()

    def test_class_conformity(self):
        assert isinstance(self.monitor, Monitor)
        assert self.monitor.classType == "NetworkMonitor"
        assert self.monitor.className == "NetworkMonitor"
        assert self.monitor.isConform == True

    def test_creation(self):
        monitor = NetworkMonitor()
        assert monitor.readOnly == True
        assert [getattr(monitor, name) for name in SETTING_NAMES] == [3, 5.0, 0.5, 0.3]
        assert monitor.monitorInterval == 10.0
        assert (monitor.monitorHostCount, monitor.monitorReachableHostCount) == (0, 0)
        assert monitor.check() == True
        for name in DURATION_NAMES:
            assert getattr(NetworkMonitor(**{name: 42}), name) == 42.0
            assert type(getattr(NetworkMonitor(**{name: 42}), name)) == float

    def test_creation_with_bad_values(self):
        for name in SETTING_NAMES:
            with self.assertRaisesRegex(TypeError, name):
                NetworkMonitor(**{name: 0})
        with self.assertRaises(TypeError):
            NetworkMonitor(monitorInterval=0)

    def test_failure_limit_conformity(self):
        for value, awaited in [(1, True), (10, True), (0, False), (-1, False), (True, False), (1.5, False), ("1", False), (None, False)]:
            assert NetworkMonitor.check_failure_limit_conformity(value) == awaited, value

    def test_properties(self):
        for name in SETTING_NAMES:
            version = self.monitor.instanceVersion
            setattr(self.monitor, name, 42)
            assert getattr(self.monitor, name) == 42
            assert self.monitor.instanceVersion == version + 1
            with self.assertRaisesRegex(TypeError, name):
                setattr(self.monitor, name, 0)
            assert getattr(self.monitor, name) == 42

        for name in ("monitorHostCount", "monitorReachableHostCount"):
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

        self.monitor.lock()
        for name in SETTING_NAMES:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

    def test_check_methods(self):
        for name, badValue in [("hostFailureLimit", 0), *[(name, -1.0) for name in DURATION_NAMES], *[(name, 5) for name in DURATION_NAMES], ("monitorName", 1)]:
            monitor = NetworkMonitor()
            assert getattr(monitor, f"check_{name}_conformity")() == True
            assert monitor.check_attributes_conformity() == True
            setattr(monitor, f"_{name}", badValue)
            assert getattr(monitor, f"check_{name}_conformity")() == False
            assert monitor.check_attributes_conformity() == False

    def test_add_host(self):
        assert self.monitor.add_host("web", "example.com", 443) == True
        assert self.events[0].subEvent == "web"
        assert (self.events[0].targetHostName, self.events[0].storageName) == ("web", "testMonitor")
        assert self.take_event_types() == [HostRegistered]

        assert self.monitor.get_host_names() == ["nas", "box", "web"]
        assert [host.hostName for host in self.monitor.get_hosts()] == ["nas", "box", "web"]
        assert self.monitor.monitorHostCount == 3
        host = self.monitor.get_host("web")
        assert (host.hostAddress, host.hostPort, host.hostState, host.readOnly) == ("example.com", 443, "unknown", False)
        assert self.monitor.get_host_state("web") == "unknown"
        assert self.monitor.get_host("absent") is None
        assert self.monitor.get_host_state("absent") == ""

    def test_add_host_with_bad_values(self):
        for name, address, port in [("nas", "192.0.2.3", 80), ("", "192.0.2.3", 80), ("a\nb", "192.0.2.3", 80), (1, "192.0.2.3", 80), ("web", "a b", 80), ("web", None, 80), ("web", "192.0.2.3", 0), ("web", "192.0.2.3", "80")]:
            assert self.monitor.add_host(name, address, port) == False
        assert self.monitor.get_host_names() == ["nas", "box"]
        assert self.events == []

    def test_error_in_create_host(self):
        for createHost, awaitedName in [(mock.Mock(side_effect=ValueError("secret")), "ValueError"), (mock.Mock(return_value="bad"), "TypeError")]:
            self.monitor.create_host = createHost
            assert self.monitor.add_host("web", "192.0.2.3", 80) == False
            assert self.events[0].subEvent == f"web: {awaitedName}"
            assert self.take_event_types() == [FailedCreateHost]
        assert self.monitor.monitorHostCount == 2

    def test_remove_host(self):
        assert self.monitor.remove_host("nas") == True
        assert self.events[0].targetHostName == "nas"
        assert self.take_event_types() == [HostUnregistered]
        assert self.monitor.remove_host("nas") == False
        self.monitor.check()
        assert self.network.askedAddresses == ["192.0.2.2"]

    def test_computers_which_answer(self):
        for number in range(4):
            assert self.monitor.check() == True
        assert self.events == []
        assert self.monitor.monitorReachableHostCount == 2
        host = self.monitor.get_host("nas")
        assert (host.hostState, host.hostConnectionState, host.hostResponseTime) == ("reachable", "connected", 0.01)

    def test_computer_which_never_answered(self):
        for number in range(2):
            assert self.check_with("unknownHost") == True
            assert self.monitor.get_host_state("nas") == "unknown"
        assert self.check_with("unknownHost") == False
        assert (self.events[0].oldState, self.events[0].newState) == ("unknown", "unreachable")
        assert self.take_event_types() == [HostUnreachable]

    def test_computer_lost_then_found_again(self):
        self.monitor.check()
        for number in range(2):
            assert self.check_with("timeout") == True
        assert self.events == []
        host = self.monitor.get_host("nas")
        assert (host.hostState, host.hostConnectionState, host.hostResponseTime) == ("reachable", "timeout", -1.0)

        assert self.check_with("timeout") == False
        event = self.events[0]
        assert (event.subEvent, event.targetHostName, event.targetHostState) == ("nas", "nas", "unreachable")
        assert (event.stateName, event.oldState, event.newState) == ("hostState", "reachable", "unreachable")
        assert event.extraData == {"hostConnectionState": "timeout"}
        assert self.monitor.monitorReachableHostCount == 1

        # only one event
        for number in range(5):
            assert self.check_with("timeout") == False
        assert self.take_event_types() == [HostUnreachable]

        assert self.check_with(0.01) == True
        assert (self.events[0].oldState, self.events[0].newState, self.events[0].targetHostState) == ("unreachable", "reachable", "reachable")
        assert self.take_event_types() == [HostReachable]

        # a new alert needs 3 new checks without answer
        for awaited in (True, True, False):
            assert self.check_with("unreachable") == awaited
        assert self.take_event_types() == [HostUnreachable]

    def test_lost_answers_which_do_not_follow_each_other(self):
        for answer in ("timeout", "timeout", 0.01, "timeout", "timeout", 0.01):
            assert self.check_with(answer) == True
        assert self.events == []

    def test_program_which_does_not_listen(self):
        for number in range(4):
            assert self.check_with("refused") == True
        assert self.events == []
        assert self.monitor.get_host_state("nas") == "reachable"
        assert self.monitor.get_host("nas").hostConnectionState == "refused"

    def test_slow_computer(self):
        for answer, awaited in [(0.5, True), (0.6, True), (0.7, True), (0.80049, False)]:
            assert self.check_with(answer) == awaited
        event = self.events[0]
        assert (event.stateName, event.oldState, event.newState) == ("hostResponseTime", "0.7", "0.8")
        assert (event.subEvent, event.targetHostState) == ("nas", "slow")
        assert self.take_event_types() == [HostSlow]
        assert self.monitor.get_host_state("nas") == "slow"
        assert self.monitor.monitorReachableHostCount == 2

        # between the two limits, or still slow: nothing
        for answer in (0.4, 0.3, 0.9):
            assert self.check_with(answer) == False
        assert self.events == []

        assert self.check_with(0.2) == True
        assert (self.events[0].oldState, self.events[0].newState) == ("0.9", "0.2")
        assert self.take_event_types() == [HostResponseNormalized]
        assert self.monitor.get_host("nas").hostState == "reachable"

        for awaited in (True, True, False):
            assert self.check_with(0.6) == awaited

    def test_slow_answers_which_do_not_follow_each_other(self):
        for answer in (0.6, 0.6, 0.01, 0.6, 0.6, "timeout", 0.6, 0.6):
            assert self.check_with(answer) == True
        assert self.events == []

    def test_slow_computer_which_is_lost(self):
        self.monitor.hostFailureLimit = 1
        assert self.check_with(0.9) == False
        assert self.check_with("timeout") == False
        assert self.events[1].oldState == "slow"
        assert self.take_event_types() == [HostSlow, HostUnreachable]

        # found again, but still slow: the speed before the silence is unknown
        assert self.check_with(0.9) == False
        assert self.events[1].oldState == ""
        assert self.take_event_types() == [HostReachable, HostSlow]

    def test_unknown_response_time(self):
        self.monitor.hostFailureLimit = 1
        assert self.check_with(0.9) == False
        self.take_event_types()

        # the program does not listen anymore: its speed is unknown
        assert self.check_with("refused") == False
        assert self.monitor.get_host_state("nas") == "slow"
        assert self.events == []

    def test_normal_limit_higher_than_the_limit(self):
        self.monitor.update({"hostFailureLimit": 1, "hostSlowNormalLimit": 2})
        assert self.check_with(0.6) == False
        assert self.check_with(0.5) == False
        assert self.check_with(0.49) == True
        assert self.take_event_types() == [HostSlow, HostResponseNormalized]

    def test_check_host(self):
        assert self.monitor.check_host("nas") == True
        assert self.network.askedAddresses == ["192.0.2.1"]
        assert self.monitor.check_host("nas", {"state": "timeout", "responseTime": -1.0}) == True
        assert self.network.askedAddresses == ["192.0.2.1"]
        assert self.monitor.check_host("absent") == False
        assert self.monitor.ask_hosts([]) == {}

    def test_time_without_check(self):
        self.network.answers["192.0.2.2"] = 0.9
        for number in range(2):
            assert self.check_with("timeout") == True

        # stopped, then started again: the old bad checks are forgotten
        stopRequest = threading.Event()
        with mock.patch.object(self.monitor, "check", side_effect=lambda: stopRequest.set()):
            self.monitor.run_checks(stopRequest)
        assert self.check_with("timeout") == True
        assert self.events == []

    def test_error_on_a_computer(self):
        assert self.check_with(ValueError("secret")) == False
        assert self.events[0].subEvent == "nas: ValueError"
        assert self.take_event_types() == [FailedCheckHosts]
        # the other computer is checked
        assert self.monitor.get_host_state("box") == "reachable"

        self.monitor.ask_host = lambda host: "bad answer"
        assert self.monitor.check() == False
        assert self.take_event_types() == [FailedCheckHosts, FailedCheckHosts]

    def test_computer_removed_by_on_event(self):
        self.monitor.hostFailureLimit = 1

        def remove(event):
            self.events.append(event)

            if isinstance(event, (HostUnreachable, HostReachable)):
                self.monitor.remove_host("nas")
                self.monitor.remove_host("box")

        self.monitor.on_event = remove
        assert self.check_with("timeout") == True
        assert self.take_event_types() == [HostUnreachable, HostUnregistered, HostUnregistered]

        self.monitor.on_event = self.events.append
        self.monitor.add_host("nas", "192.0.2.1", 445)
        assert self.monitor.check() == False
        self.events.clear()
        self.monitor.on_event = remove
        assert self.check_with(0.9) == True
        assert self.take_event_types() == [HostReachable, HostUnregistered]

    def test_locked_host(self):
        host = self.monitor.get_host("nas")
        host.lock()
        for awaited in (True, True, False):
            assert self.check_with("timeout") == awaited
        assert self.monitor.get_host_state("nas") == "unreachable"
        assert host.hostState == "unknown"
        assert self.check_with(0.01) == True
        assert self.take_event_types() == [HostUnreachable, HostReachable]

    def test_locked_monitor(self):
        self.monitor.lock()
        assert self.monitor.add_host("web", "192.0.2.3", 80) == False
        assert self.monitor.remove_host("nas") == False
        assert self.monitor.check() == True
        assert self.monitor.monitorReachableHostCount == 2

    def test_many_computers(self):
        for number in range(MAX_HOST_CHECKS * 2):
            assert self.monitor.add_host(f"host {number}", "192.0.2.1", 80) == True
        assert self.monitor.check() == True
        assert self.monitor.monitorReachableHostCount == MAX_HOST_CHECKS * 2 + 2

    def test_start_and_stop(self):
        assert self.monitor.start() == True
        assert self.monitor.stop() == True
        assert self.events[0].targetMonitorHostCount == 2
        assert self.take_event_types() == [NetworkMonitorStarted, NetworkMonitorStopped]

    def test_event_text_and_log_level(self):
        for event, awaitedText, awaitedLevel in [
            (HostUnreachable(subEvent="nas", extraData={"hostConnectionState": "timeout"}), "host unreachable: nas (timeout)", "WARNING"),
            (HostUnreachable(subEvent="nas"), "host unreachable: nas", "WARNING"),
            (HostReachable(subEvent="nas"), "host reachable: nas", "INFO"),
            (HostSlow(subEvent="nas", newState="0.8"), "host slow: nas (0.8 s)", "WARNING"),
            (HostResponseNormalized(subEvent="nas", newState="0.1"), "host response normalized: nas (0.1 s)", "INFO"),
            (FailedCheckHosts(subEvent="nas: ValueError"), "failed check hosts: nas: ValueError", "ERROR")
        ]:
            assert self.monitor.get_event_text(event) == awaitedText
            assert self.monitor.get_event_log_level(event) == awaitedLevel

    """discovery"""
    def discover(self, *hosts):
        """
            method used for simulate the announcement of programs
        """
        for host in hosts:
            self.monitor.handle_senna_host(host)

    def get_event_names(self):
        return [(event.className, event.subEvent) for event in self.events]

    def test_start_and_stop_discovery(self):
        self.isolate_discovery()
        self.replace(NetworkDiscoveryTool, "find_external_hosts", lambda: [self.create_external_host("192.0.2.1", "box")])
        assert self.monitor.monitorDiscoveryIsRunning == False
        assert self.monitor.stop_discovery() == False

        for secretKey, findExternalHosts in (("short", True), (None, True), ("", False), (self.secretKey, "yes")):
            assert self.monitor.start_discovery(secretKey, findExternalHosts) == False

        assert self.monitor.start_discovery(self.secretKey) == True
        assert self.monitor.monitorDiscoveryIsRunning == True
        assert self.monitor.start_discovery(self.secretKey) == False
        assert NetworkDiscoveryTool.send_announcement("kitchen", "client", -1, self.secretKey) == True

        def is_discovered():
            NetworkDiscoveryTool.send_announcement("kitchen", "client", -1, self.secretKey)
            return len(self.monitor.get_discovered_hosts()) == 2

        assert self.wait_until(is_discovered) == True
        assert [host.hostName for host in self.monitor.get_discovered_hosts()] == ["kitchen", "box"]
        assert sorted(self.get_event_names()) == [("HostDiscovered", "box"), ("HostDiscovered", "kitchen")]

        # they are not watched like the computers of add_host
        assert self.monitor.get_host_names() == ["nas", "box"]

        self.monitor.lock()
        assert self.monitor.stop_discovery() == False
        self.monitor.unlock()
        assert self.monitor.stop_discovery() == True
        assert self.monitor.monitorDiscoveryIsRunning == False
        assert len(self.monitor.get_discovered_hosts()) == 2

        # without key: only the other computers, and the old list is forgotten
        self.replace(NetworkDiscoveryTool, "find_external_hosts", lambda: [])
        assert self.monitor.start_discovery() == True
        assert self.monitor.get_discovered_hosts() == []

        # the stop of the monitor also stops its discovery
        assert self.monitor.stop() == False
        assert self.monitor.monitorDiscoveryIsRunning == False

        with self.assertRaises(PermissionError):
            self.monitor.monitorDiscoveryIsRunning = True

    def test_failed_start_discovery(self):
        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError("secret text")):
            assert self.monitor.start_discovery() == False
        assert self.monitor.monitorDiscoveryIsRunning == False
        assert self.events[-1].className == "FailedStartNetworkMonitor"
        assert self.events[-1].subEvent == "discovery: RuntimeError"

    def test_discovered_programs(self):
        self.discover(SennaHost(hostName="server", hostAddress="192.0.2.3", hostPort=25050, readOnly=False))
        event = self.events[-1]
        assert (event.className, event.targetHostName, event.oldState, event.newState) == ("HostDiscovered", "server", "unknown", "reachable")

        # the program has started again on another port
        newHost = SennaHost(hostName="server", hostAddress="192.0.2.3", hostPort=25060, readOnly=False)
        newHost.set_response("")
        self.discover(newHost)
        host = self.monitor.get_discovered_hosts()[0]
        assert (host.hostPort, host.hostLastResponseDatetime) == (25060, newHost.hostLastResponseDatetime)
        assert len(self.events) == 1

    def test_discovered_computers(self):
        self.monitor.handle_external_hosts([self.create_external_host("192.0.2.1"), self.create_external_host("192.0.2.2", "tv", "a4:2b:b0:01:02:04")])
        assert self.get_event_names() == [("HostDiscovered", "unknown computer"), ("HostDiscovered", "tv")]

        # new address and name of the first one, name of the second one not found this time
        self.monitor.handle_external_hosts([self.create_external_host("192.0.2.5", "phone"), self.create_external_host("192.0.2.2", "", "a4:2b:b0:01:02:04")])
        assert [(host.hostAddress, host.hostName) for host in self.monitor.get_discovered_hosts()] == [("192.0.2.5", "phone"), ("192.0.2.2", "tv")]
        assert len(self.events) == 2

    def test_computer_which_begins_to_use_senna(self):
        self.monitor.handle_external_hosts([self.create_external_host("192.0.2.1"), self.create_external_host("192.0.2.2", "tv", "a4:2b:b0:01:02:04")])
        self.discover(SennaHost(hostName="kitchen", hostAddress="192.0.2.1", readOnly=False))
        assert [host.hostName for host in self.monitor.get_discovered_hosts()] == ["kitchen", "tv"]

        # the next search does not add it again
        self.monitor.handle_external_hosts([self.create_external_host("192.0.2.1")])
        assert [host.hostName for host in self.monitor.get_discovered_hosts()] == ["kitchen", "tv"]

    def test_program_with_two_addresses(self):
        def announce(address):
            self.discover(SennaHost(hostName="server", hostAddress=address, readOnly=False))
            return self.monitor.get_discovered_hosts()[0].hostAddress

        with mock.patch.object(time, "monotonic", return_value=1000.0) as clock:
            assert [announce("192.0.2.3"), announce("192.0.2.4"), announce("192.0.2.3")] == ["192.0.2.3"] * 3
            assert self.monitor.get_senna_addresses() == ["192.0.2.3", "192.0.2.4"]

            # the cable of the first address is unplugged
            clock.return_value = 1010.0
            assert announce("192.0.2.4") == "192.0.2.3"
            clock.return_value = 1016.0
            assert announce("192.0.2.4") == "192.0.2.4"
            clock.return_value = 1301.0
            assert self.monitor.get_senna_addresses() == ["192.0.2.4"]
        assert len(self.events) == 1

    def test_lost_computers(self):
        with mock.patch.object(time, "monotonic", return_value=1000.0) as clock:
            self.monitor.handle_external_hosts([self.create_external_host("192.0.2.1")])
            self.discover(SennaHost(hostName="server", hostAddress="192.0.2.3", readOnly=False))
            host = self.monitor.get_discovered_hosts()[0]

            clock.return_value = 1015.0
            self.monitor.forget_lost_hosts("sennaHost", 15.0)
            assert len(self.events) == 2
            clock.return_value = 1016.0
            self.monitor.forget_lost_hosts("sennaHost", 15.0)
            event = self.events[-1]
            assert (event.className, event.subEvent, event.oldState, event.newState, event.targetHostState) == ("HostLost", "server", "reachable", "unreachable", "unreachable")
            assert host.hostState == "unreachable"

            self.monitor.forget_lost_hosts("externalHost", 15.0)
            assert self.get_event_names()[-1] == ("HostLost", "unknown computer")
            assert self.monitor.get_discovered_hosts() == []

            # on_event forgets the second computer during the loss of the first one
            self.discover(SennaHost(hostName="a", readOnly=False), SennaHost(hostName="b", readOnly=False))
            self.monitor.on_event = lambda event: self.monitor._discoveredHosts.clear()
            clock.return_value = 1100.0
            self.monitor.forget_lost_hosts("sennaHost", 15.0)
            assert self.monitor.get_discovered_hosts() == []

    def test_locked_discovered_host(self):
        with mock.patch.object(time, "monotonic", return_value=1000.0) as clock:
            host = SennaHost(hostName="server", hostAddress="192.0.2.3", hostState="reachable")
            self.discover(host, SennaHost(hostName="server", hostAddress="192.0.2.4", hostPort=80))
            assert (host.hostAddress, host.hostPort) == ("192.0.2.3", -1)

            clock.return_value = 1016.0
            self.monitor.forget_lost_hosts("sennaHost", 15.0)
            assert host.hostState == "reachable"
            assert self.get_event_names()[-1] == ("HostLost", "server")

    def test_error_during_the_discovery(self):
        self.isolate_discovery()
        self.replace(networkMonitorModule, "EXTERNAL_HOST_SEARCH_INTERVAL", 0.01)
        self.replace(networkMonitorModule, "NETWORK_SERVER_LISTEN_INTERVAL", 0.01)

        # the two works continue after an error
        with mock.patch.object(NetworkDiscoveryTool, "find_external_hosts", side_effect=ValueError("secret text")) as search:
            with mock.patch.object(NetworkDiscoveryTool, "receive_announcement", side_effect=KeyError("secret text")) as reception:
                assert self.monitor.start_discovery(self.secretKey) == True
                assert self.wait_until(lambda: search.call_count > 2 and reception.call_count > 2) == True
                assert self.monitor.stop_discovery() == True
                time.sleep(0.1)

        assert set(event.subEvent for event in self.events) == {"discovery: ValueError", "discovery: KeyError"}
        assert set(type(event) for event in self.events) == {FailedCheckHosts}

    def test_discovery_port_not_opened(self):
        self.replace(NetworkDiscoveryTool, "start_listening_announcements", lambda: None)
        assert self.monitor.start_discovery(self.secretKey, findExternalHosts=False) == True
        assert self.wait_until(lambda: len(self.events) == 1) == True
        assert self.events[0].subEvent == "discovery port not opened"
        assert self.monitor.stop_discovery() == True

    def test_end_of_the_discovery(self):
        self.isolate_discovery()
        stopRequest = threading.Event()

        # the stop is asked during the search: its result is ignored
        def find_external_hosts():
            stopRequest.set()
            return [self.create_external_host("192.0.2.1")]

        def receive_announcement(listener, secretKey, timeout):
            stopRequest.set()
            return SennaHost(hostName="server", readOnly=False)

        self.replace(NetworkDiscoveryTool, "find_external_hosts", find_external_hosts)
        self.replace(NetworkDiscoveryTool, "receive_announcement", receive_announcement)
        self.monitor.search_external_hosts(stopRequest)
        stopRequest.clear()
        self.monitor.listen_senna_hosts(self.secretKey, stopRequest)
        assert self.monitor.get_discovered_hosts() == []
        assert self.events == []

    def test_update(self):
        values = {"hostFailureLimit": 5, "hostTimeout": 1.5, "hostSlowLimit": 2.5, "hostSlowNormalLimit": 1.0, "monitorName": "updated"}
        assert self.monitor.update(values | {"unknown": 1}) == True
        for name in values:
            assert getattr(self.monitor, name) == values[name], name

        assert self.monitor.update({"unknown": 1}) == False
        assert self.monitor.update("bad") == False
        with self.assertRaises(TypeError):
            self.monitor.update({"hostTimeout": "bad"})

        self.monitor.lock()
        assert self.monitor.update({"hostFailureLimit": 1}) == False

    def test_to_dict_and_from_dict(self):
        data = NetworkMonitor(hostFailureLimit=5, hostTimeout=1.5, hostSlowLimit=2.5, hostSlowNormalLimit=1.0).to_dict()
        assert [data[name] for name in SETTING_NAMES] == [5, 1.5, 2.5, 1.0]
        assert self.monitor.from_dict(data) == True
        assert self.monitor.hostFailureLimit == 5
        # the watched computers do not change
        assert self.monitor.monitorHostCount == 2
        self.monitor.unlock()

        for badData in (data | {"hostFailureLimit": 7, "hostTimeout": "bad"}, {"hostFailureLimit": 7}, "bad"):
            assert self.monitor.from_dict(badData) == False
            assert self.monitor.hostFailureLimit == 5

        self.monitor.lock()
        assert self.monitor.from_dict(data) == False
        self.monitor._hostFailureLimit = 0
        assert self.monitor.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.monitor.to_dict()

        with mock.patch.object(Monitor, "from_dict", return_value=False):
            assert self.monitor.from_dict(data) == False
        with mock.patch.object(Monitor, "to_dict", return_value=False):
            assert self.monitor.to_dict() == {}

    def test__str__(self):
        text = str(self.monitor)
        for line in ("hostFailureLimit: 3", "hostTimeout: 5.0", "hostSlowLimit: 0.5", "hostSlowNormalLimit: 0.3", "monitorHostCount: 2", "monitorReachableHostCount: 0"):
            assert line in text

        self.monitor._hostTimeout = 1
        assert str(self.monitor) == NOT_CONFORM_TEXT
