"""extra import"""
import time
import unittest

"""core imports"""
from classes.monitors.protocolMonitor import *
from tests.commons.testHelpers.testProtocols import *

class Test_protocolMonitor_f(ProtocolManagersTests, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitor

            heritage:
                ProtocolManagersTests

            test list:
                in the background, a USB key is removed then plugged again: the protocol works again alone
    """

    def wait_for(self, condition):
        """
            method used for wait until a condition is True, 30 seconds maximum
        """
        limit = time.monotonic() + 30

        while condition() == False and time.monotonic() < limit:
            time.sleep(0.02)

        assert condition() == True

    def test_scenario_usb_key(self):
        protocolManager = self.create_manager_with_protocol()
        assert protocolManager.activate_protocol(self.protocol.uuid) == True
        names = []

        class KeyMonitor(ProtocolMonitor):
            """
                example of program: it only writes what happens
            """
            def on_event(self, event):
                names.append(type(event).__name__)

        monitor = KeyMonitor(monitorName="protocols", monitorInterval=0.05, logFilePath=os.path.join(self.directory, "logs", "monitor.log"), protocolRetryInterval=0.05, protocolMaxRetryInterval=0.2, readOnly=False)
        assert monitor.set_protocol_manager(protocolManager) == True
        self.addCleanup(monitor.stop)
        assert monitor.start() == True

        # the key is removed: the alert is given
        self.protocol.hardwareAnswer = False
        assert self.protocol.lose_connection("unplugged") == True
        self.wait_for(lambda: "FailedReconnectProtocol" in names)
        assert self.protocol.protocolIsStarted == False

        # the key is plugged again: nobody has to do anything
        self.protocol.hardwareAnswer = True
        self.wait_for(lambda: "ProtocolReconnected" in names)
        assert self.protocol.protocolIsStarted == monitor.stop() == True
        assert names == ["ProtocolMonitorStarted", "FailedReconnectProtocol", "ProtocolReconnected", "ProtocolMonitorStopped"]

        with open(monitor.logFilePath, encoding="utf-8") as logFile:
            assert "protocol reconnected: zwave" in logFile.read()
