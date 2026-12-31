"""extra import"""
import threading
import unittest

"""core imports"""
from classes.monitors.protocolMonitor import *
from tests.commons.testHelpers.testProtocols import *

class Test_protocolMonitor_s(ProtocolManagersTests, unittest.TestCase):
    """
        security testing class of the ProtocolMonitor

            heritage:
                ProtocolManagersTests

            test list:
                a protocol disabled by the user is never started
                the message of an error of the hardware never goes in the events or in the log
                protocols never saved with the monitor
                the managers answer while a protocol starts
    """

    def create_monitor(self):
        """
            method used for create a monitor which keeps its events, with the protocol of the lamp disabled
        """
        self.protocolManager = self.create_manager_with_protocol()
        self.monitorEvents = []
        monitor = ProtocolMonitor(logFilePath=os.path.join(self.directory, "logs", "monitor.log"), readOnly=False)
        monitor.on_event = self.monitorEvents.append
        assert monitor.set_protocol_manager(self.protocolManager) == True

        return monitor

    def test_security_disabled_protocol(self):
        monitor = self.create_monitor()

        # even if something asked its start
        self.protocol._startIsAsked = True
        assert monitor.check() == True
        assert monitor.try_to_start(self.protocol) == False
        assert self.protocol.calls == []

    def test_security_hardware_message(self):
        monitor = self.create_monitor()
        self.protocol.hardwareAnswer = ValueError("valeur-secrete")
        assert self.protocolManager.activate_protocol(self.protocol.uuid) == True
        monitor.get_retry_delay = lambda protocol, attemptsCount: 0

        for number in range(4):
            assert monitor.check() == False

        assert [type(event).__name__ for event in self.monitorEvents] == ["FailedReconnectProtocol"]
        assert "valeur-secrete" not in self.monitorEvents[0].to_json() + str(self.monitorEvents[0])

        with open(monitor.logFilePath, encoding="utf-8") as logFile:
            assert "valeur-secrete" not in logFile.read()

    def test_security_protocols_never_saved(self):
        monitor = self.create_monitor()
        assert self.protocolManager.activate_protocol(self.protocol.uuid) == monitor.check() == True
        assert "zwave" not in monitor.to_json()
        copy = ProtocolMonitor.__init_from_json__(monitor.to_json())
        assert (copy.protocolManager, copy.monitorProtocolCount) == (None, 0)

    def test_security_no_blocking(self):
        monitor = self.create_monitor()
        assert self.protocolManager.activate_protocol(self.protocol.uuid) == self.protocol.lose_connection("unplugged") == True
        isStarting = threading.Event()
        canAnswer = threading.Event()
        self.addCleanup(canAnswer.set)

        def slow_connect():
            isStarting.set()
            return canAnswer.wait(30)

        self.protocol.connect = slow_connect
        checkThread = threading.Thread(target=monitor.check, daemon=True)
        checkThread.start()
        assert isStarting.wait(30) == True

        # the managers answer while the hardware is slow
        answers = []
        reader = threading.Thread(target=lambda: answers.append((len(self.manager.get_devices()) > 0, len(self.protocolManager.get_protocols()))), daemon=True)
        reader.start()
        reader.join(10)
        assert answers == [(True, 1)]

        canAnswer.set()
        checkThread.join(30)
        assert self.protocol.protocolIsStarted == True
