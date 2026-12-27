"""extra import"""
import os
import tempfile
import threading
import unittest

"""core imports"""
from classes.monitors.monitor import *

class Test_monitor_s(unittest.TestCase):
    """
        security testing class of the Monitor

            test scenarios:
                1. A locked monitor can not be modified, but its checks continue
                2. The text of an error is never written: it can contain a secret
                3. A name with several lines can not create a false entry in the log
                4. Several starts at the same time give only one monitor
                5. The error of a mod never stops the monitor
    """

    def test_security_locked_monitor(self):
        monitor = Monitor(monitorInterval=0.01, readOnly=False)
        assert monitor.start() == True

        try:
            monitor.lock()
            checksum = monitor.checksum
            checkCount = monitor.monitorCheckCount

            assert monitor.stop() == False
            assert monitor.update({"monitorInterval": 100}) == False
            assert monitor.from_dict(Monitor().to_dict()) == False

            limit = time.monotonic() + 20
            while monitor.monitorCheckCount < checkCount + 3 and time.monotonic() < limit:
                time.sleep(0.01)
            assert monitor.monitorCheckCount >= checkCount + 3
            assert monitor.checksum == checksum
        finally:
            monitor.unlock()
            assert monitor.stop() == True

    def test_security_text_of_the_errors(self):
        class SecretMonitor(Monitor):
            def execute_check(self):
                raise ValueError("valeur-secrete")

            def on_event(self, event):
                raise ValueError("valeur-secrete")

        with tempfile.TemporaryDirectory() as directory:
            monitor = SecretMonitor(logFilePath=os.path.join(directory, "monitor.log"))
            assert monitor.check() == False

            with open(monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
                content = logFile.read()
            assert "ValueError" in content
            assert "valeur-secrete" not in content

    def test_security_false_log_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            monitor = Monitor(monitorName="name\nfalse entry", logFilePath=os.path.join(directory, "monitor.log"))
            assert monitor.write_log("message\nfalse entry") == True
            assert len(LogFileTool.read_log_entries(monitor.logFilePath)) == 1

    def test_security_only_one_monitor(self):
        monitor = Monitor(monitorInterval=60, readOnly=False)
        results = []
        threads = [threading.Thread(target=lambda: results.append(monitor.start())) for number in range(10)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        assert results.count(True) == 1
        assert monitor.stop() == True

    def test_security_error_of_a_mod(self):
        class BrokenMonitor(Monitor):
            def on_event(self, event):
                raise RuntimeError("bug of the mod")

        monitor = BrokenMonitor(readOnly=False)
        assert monitor.start() == True
        assert monitor.monitorIsRunning == True
        assert monitor.stop() == True
