"""extra import"""
import time
import unittest

"""core imports"""
from classes.monitors.domicileMonitor import *
from tests.commons.testHelpers.testStorages import *

class Test_domicileMonitor_f(DomicilesTests, unittest.TestCase):
    """
        functional testing class of the DomicileMonitor

            heritage:
                DomicilesTests

            test list:
                in the background, the changes of another program are signaled
    """

    def test_scenario_another_program(self):
        home = self.create_manager()
        browser = DomicileManager(readOnly=False)
        assert browser.open(self.create_storage()) == True
        names = []

        class HomeMonitor(DomicileMonitor):
            """
                example of program: it only writes what happens
            """
            def on_event(self, event):
                names.append(type(event).__name__)

        monitor = HomeMonitor(monitorName="domiciles", monitorInterval=0.05, logFilePath=os.path.join(self.directory, "logs", "monitor.log"), readOnly=False)
        assert monitor.set_domicile_manager(home) == True
        self.addCleanup(monitor.stop)
        assert monitor.start() == True
        limit = time.monotonic() + 30

        while monitor.monitorDomicileCount == 0 and time.monotonic() < limit:
            time.sleep(0.02)

        assert browser.set_domicile_status(self.domicileId, "holiday") == True

        while "DomicileStatusChanged" not in names and time.monotonic() < limit:
            time.sleep(0.02)

        assert monitor.stop() == True
        assert names == ["DomicileMonitorStarted", "DomicileStatusChanged", "DomicileMonitorStopped"]

        with open(monitor.logFilePath, encoding="utf-8") as logFile:
            assert "domicile status changed: Maison" in logFile.read()