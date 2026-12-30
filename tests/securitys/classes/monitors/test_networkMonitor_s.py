"""extra import"""
import os
import tempfile
import threading
import unittest

"""core imports"""
from classes.monitors.networkMonitor import *
from tests.commons.testHelpers.testHosts import *

class Test_networkMonitor_s(unittest.TestCase):
    """
        security testing class of the NetworkMonitor

            test scenarios:
                1. The address of a computer and the text of an error are never in the log, the events or the saved monitor
                2. A name can not write a false line in the log
                3. A computer which does not answer does not delay the others
                4. An error in on_event does not stop the monitor
                5. Computers added and removed by several threads during the checks
    """

    def setUp(self):
        self.network = SimulatedNetwork()
        self.network.install(self)

    def test_security_secret_address(self):
        with tempfile.TemporaryDirectory() as directory:
            events = []
            monitor = NetworkMonitor(hostFailureLimit=1, logFilePath=os.path.join(directory, "network.log"), readOnly=False)
            monitor.on_event = events.append
            monitor.add_host("nas", "198.51.100.7", 445)
            monitor.add_host("web", "adresse-secrete.example", 443)

            for answer in ("timeout", 0.9, 0.01, ValueError("198.51.100.7 adresse-secrete.example")):
                self.network.answers = {"198.51.100.7": answer, "adresse-secrete.example": answer}
                monitor.check()
            monitor.remove_host("nas")

            with open(monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
                exported = [logFile.read(), monitor.to_json(), str(monitor), *[event.to_json() for event in events], *[str(event) for event in events]]

            assert len(events) == 13
            for text in exported:
                assert "198.51.100.7" not in text
                assert "adresse-secrete" not in text

    def test_security_name_on_several_lines(self):
        monitor = NetworkMonitor(readOnly=False)
        for name in ("nas\nERROR false line", "nas\r", "a" * 101):
            assert monitor.add_host(name, "192.0.2.1", 80) == False
        assert monitor.get_host_names() == []

    def test_security_silent_computers(self):
        monitor = NetworkMonitor(readOnly=False)
        barrier = threading.Barrier(8)

        def ask_host(host):
            # the 8 computers must be asked at the same time, else the barrier breaks
            barrier.wait(20)
            return {"state": "timeout", "responseTime": -1.0}

        monitor.ask_host = ask_host
        for number in range(8):
            monitor.add_host(f"host {number}", "192.0.2.1", 80)
        assert monitor.check() == True
        assert barrier.broken == False

    def test_security_error_in_on_event(self):
        monitor = NetworkMonitor(hostFailureLimit=1, readOnly=False)
        monitor.add_host("nas", "192.0.2.1", 445)
        monitor.add_host("box", "192.0.2.2", 80)

        def on_event(event):
            raise ValueError("error of a mod")

        monitor.on_event = on_event
        assert monitor.check() == False
        assert [host.hostState for host in monitor.get_hosts()] == ["unreachable", "unreachable"]

    def test_security_several_threads(self):
        monitor = NetworkMonitor(monitorInterval=0.001, readOnly=False)
        errors = []

        def add_and_remove(number: int):
            try:
                for index in range(20):
                    name = f"{number}-{index}"
                    assert monitor.add_host(name, "192.0.2.1", 80) == True
                    assert monitor.get_host(name) is not None
                    assert monitor.get_host_state(name) != ""
                    assert monitor.monitorReachableHostCount == 0
                    assert len(monitor.get_hosts()) > 0
                    assert monitor.remove_host(name) == True
            except Exception as error:
                errors.append(error)

        assert monitor.start() == True
        threads = [threading.Thread(target=add_and_remove, args=(number,)) for number in range(5)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert monitor.monitorIsRunning == True
        assert monitor.stop() == True
        assert errors == []
        assert monitor.monitorHostCount == 0
