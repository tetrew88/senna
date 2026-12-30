"""extra import"""
import unittest

"""core imports"""
from classes.monitors import networkMonitor as networkMonitorModule
from classes.monitors.networkMonitor import NetworkMonitor
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonToolTests_f import *
from tests.commons.testHelpers.testClients import *
from tests.commons.testHelpers.testDiscoveries import *

class Test_networkDiscoveryTool_f(DiscoveryTests, NetworkClientTests, CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkDiscoveryTool

            heritage:
                DiscoveryTests
                NetworkClientTests
                CommonToolTests_f

            test scenarios (in addition to the inherited tests):
                1. A client finds its server from its name, without knowing its address
                2. The server starts again on another port: the client finds it again
                3. All the programs of the network are listed
                4. A monitor sees a server which appears, then which disappears
    """

    coreClass = NetworkDiscoveryTool

    def setUp(self):
        self.baseData = {"id": 1, "toolId": 10, "readOnly": False, "toolConfig": {"room": "kitchen"}}
        self.isolate_discovery()
        self.use_short_delays()

    def test_scenario_client_without_address(self):
        server = self.create_server(networkServerAddress="0.0.0.0")
        assert server.start(self.secretKey) == True

        # the port of the client is bad: the one of the announcement is used
        client = self.create_network_client(1, networkClientServerAddress="")
        assert client.start(self.secretKey) == True
        assert client.wait_connection(20) == True
        assert client.networkClientServerAddress == ""

        # the server starts again on another port
        assert server.stop() == True
        assert self.wait_until(lambda: client.networkClientIsConnected == False) == True
        assert server.start(self.secretKey) == True
        assert client.wait_connection(20) == True

    def test_scenario_list_of_the_programs(self):
        server = self.create_server(networkServerAddress="0.0.0.0")
        assert server.start(self.secretKey) == True
        client = self.create_network_client(networkClientServerAddress="")
        assert client.start(self.secretKey) == True
        self.replace(NetworkDiscoveryTool, "find_external_hosts", lambda: [self.create_external_host("192.0.2.1", "box")])

        hosts = NetworkDiscoveryTool.find_hosts(self.secretKey, 1)
        assert [(host.className, host.hostName) for host in hosts] == [("SennaHost", "homeAutomationSystem"), ("SennaHost", "kitchen"), ("ExternalHost", "box")]
        assert [host.sennaHostRole for host in hosts[:2]] == ["server", "client"]
        assert hosts[0].hostPort == server.networkServerListenedPort

    def test_scenario_monitor(self):
        self.replace(networkMonitorModule, "SENNA_HOST_LOST_DELAY", 1.0)
        server = self.create_server(networkServerAddress="0.0.0.0")
        assert server.start(self.secretKey) == True

        events = []
        monitor = NetworkMonitor(readOnly=False)
        monitor.on_event = events.append
        self.addCleanup(monitor.stop_discovery)
        assert monitor.start_discovery(self.secretKey, findExternalHosts=False) == True
        assert self.wait_until(lambda: len(events) == 1) == True
        assert [host.hostName for host in monitor.get_discovered_hosts()] == ["homeAutomationSystem"]

        assert server.stop() == True
        assert self.wait_until(lambda: len(events) == 2) == True
        assert monitor.get_discovered_hosts() == []
        assert [(event.className, event.subEvent) for event in events] == [("HostDiscovered", "homeAutomationSystem"), ("HostLost", "homeAutomationSystem")]
