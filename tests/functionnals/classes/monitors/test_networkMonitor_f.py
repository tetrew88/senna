"""extra import"""
import os
import tempfile
import time
import unittest

"""core imports"""
from classes.monitors.networkMonitor import *
from tests.commons.testHelpers.testConnections import *
from tests.commons.testHelpers.testHosts import *

class Test_networkMonitor_f(ConnectionTests, unittest.TestCase):
    """
        functional testing class of the NetworkMonitor

            heritage:
                ConnectionTests

            test scenarios:
                1. Real connections: a program listens, then it stops to listen
                2. In the background: a NAS is lost, found again, then slow, all is in the log
                3. A mod reacts to the alerts and has its own Host
                4. The settings are saved, then used by a new monitor
    """

    def wait_for(self, condition):
        """
            method used for wait until a condition is true, 30 seconds at most
        """
        limit = time.monotonic() + 30

        while condition() == False and time.monotonic() < limit:
            time.sleep(0.02)

        assert condition() == True

    def test_scenario_real_connections(self):
        listener, port = self.open_listener()

        # hostSlowLimit: the computer which executes the tests can be slow
        monitor = NetworkMonitor(hostSlowLimit=60, readOnly=False)
        assert monitor.add_host("program", "127.0.0.1", port) == True
        assert monitor.add_host("closed", "localhost", self.get_closed_port()) == True
        assert monitor.check() == True

        assert monitor.get_host("program").hostConnectionState == "connected"
        assert 0 <= monitor.get_host("program").hostResponseTime < 5
        assert monitor.get_host("closed").hostConnectionState == "refused"
        assert monitor.monitorReachableHostCount == 2

    def test_scenario_lost_nas_in_the_background(self):
        network = SimulatedNetwork()
        network.install(self)
        network.answers = {"192.0.2.1": 0.01}

        with tempfile.TemporaryDirectory() as directory:
            monitor = NetworkMonitor(monitorName="network", monitorInterval=0.01, logFilePath=os.path.join(directory, "logs", "network.log"), readOnly=False)
            self.addCleanup(monitor.stop)
            assert monitor.add_host("nas", "192.0.2.1", 445) == True
            assert monitor.start() == True

            for answer, awaitedState in [(0.01, "reachable"), ("timeout", "unreachable"), (0.01, "reachable"), (0.8, "slow"), (0.1, "reachable")]:
                network.answers["192.0.2.1"] = answer
                self.wait_for(lambda: monitor.get_host_state("nas") == awaitedState)

            assert monitor.stop() == True
            entries = LogFileTool.read_log_entries(monitor.logFilePath)
            assert [(entry["level"], entry["message"]) for entry in entries] == [
                ("INFO", "host registered: nas"),
                ("INFO", "network monitor started"),
                ("WARNING", "host unreachable: nas (timeout)"),
                ("INFO", "host reachable: nas"),
                ("WARNING", "host slow: nas (0.8 s)"),
                ("INFO", "host response normalized: nas (0.1 s)"),
                ("INFO", "network monitor stopped")
            ]

    def test_scenario_reaction_of_a_mod(self):
        class RoomHost(Host):
            """
                example of mod: a computer which knows its room
            """
            @property
            def room(self):
                return self.hostName.split(" ")[-1]

        class MessageMonitor(NetworkMonitor):
            """
                example of mod: a message is prepared when a computer is lost or found again
            """
            def __init__(self, **attributes):
                NetworkMonitor.__init__(self, **attributes)
                self.messages = []

            def create_host(self, name, address, port):
                return RoomHost(hostName=name, hostAddress=address, hostPort=port, readOnly=False)

            def on_event(self, event):
                if isinstance(event, HostUnreachable):
                    self.messages.append(f"problem in the {self.get_host(event.targetHostName).room}")
                elif isinstance(event, HostReachable):
                    self.messages.append("all is good")

        network = SimulatedNetwork()
        network.install(self)
        monitor = MessageMonitor(hostFailureLimit=1, readOnly=False)
        assert monitor.add_host("raspberry kitchen", "192.0.2.5", 22) == True
        assert monitor.check() == False
        network.answers = {"192.0.2.5": 0.01}
        assert monitor.check() == True
        assert monitor.messages == ["problem in the kitchen", "all is good"]

    def test_scenario_saved_settings(self):
        saved = NetworkMonitor(monitorName="network", hostFailureLimit=1).to_json()
        network = SimulatedNetwork()
        network.install(self)

        monitor = NetworkMonitor.__init_from_json__(saved)
        assert (monitor.monitorName, monitor.monitorHostCount) == ("network", 0)
        monitor.unlock()
        assert monitor.add_host("nas", "192.0.2.1", 445) == True
        assert monitor.check() == False
