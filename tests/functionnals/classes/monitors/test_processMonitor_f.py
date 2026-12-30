"""extra import"""
import os
import subprocess
import tempfile
import time
import unittest

"""core imports"""
from classes.monitors.processMonitor import *
from tests.commons.testHelpers.testPrograms import *

# senna in another program: it watches a program, then it ends without stopping it
OTHER_SENNA = """
import sys
from classes.monitors.processMonitor import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

monitor = ProcessMonitor(monitorInterval=0.05, readOnly=False)
process = Process(processCommand=[*WAITING_COMMAND, "other-senna"], processDirectory=sys.argv[1], readOnly=False)
monitor.add_process("server", process)
monitor.start()

while process.processIsRunning == False:
    time.sleep(0.05)

monitor.stop()
print(process.processPid)
"""

class Test_processMonitor_f(unittest.TestCase):
    """
        functional testing class of the ProcessMonitor

            test scenarios:
                1. In the background: a program crashes, it is started again, all is in the log
                2. senna ends then starts again: the program continued and it is found again
                3. A mod reacts to the events: it stops the monitor when a program is given up
    """

    def wait_for(self, condition):
        """
            method used for wait until a condition is true, 30 seconds at most
        """
        limit = time.monotonic() + 30

        while condition() == False and time.monotonic() < limit:
            time.sleep(0.02)

        assert condition() == True

    def test_scenario_crash_in_the_background(self):
        with tempfile.TemporaryDirectory() as directory:
            process = Process(processCommand=[*WAITING_COMMAND, "background"], readOnly=False)
            monitor = ProcessMonitor(monitorName="home", monitorInterval=0.05, logFilePath=os.path.join(directory, "logs", "monitor.log"), readOnly=False)
            self.addCleanup(process.kill)
            self.addCleanup(monitor.stop)
            assert monitor.add_process("server", process) == True
            assert monitor.start() == True

            self.wait_for(lambda: monitor.monitorRunningProcessCount == 1 and process.processIsRunning)
            oldPid = process.processPid
            assert ProcessTool.kill_process(oldPid) == True
            self.wait_for(lambda: process.processPid not in (oldPid, UNKNOWN_PROCESS_PID) and process.processIsRunning)

            # the monitor stops, the program continues
            assert monitor.stop() == True
            assert ProcessTool.process_exists(process.processPid, process.processIdentity) == True

            entries = LogFileTool.read_log_entries(monitor.logFilePath)
            assert [entry["message"].split(" (")[0] for entry in entries] == [
                "process registered: server", "process monitor started", "process started: server",
                "process crashed: server", "process restarted: server", "process monitor stopped"
            ]
            assert f"(pid {oldPid})" in entries[3]["message"]
            assert entries[3]["level"] == "WARNING"

    def test_scenario_senna_starts_again(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run([ProcessTool.get_python_path(), "-c", OTHER_SENNA, directory], capture_output=True, text=True, timeout=60)
            assert result.returncode == 0, result.stderr
            pid = int(result.stdout)
            self.addCleanup(ProcessTool.kill_process, pid)
            assert ProcessTool.process_exists(pid) == True

            # the new senna gives the same command: no second copy is started
            process = Process(processCommand=[*WAITING_COMMAND, "other-senna"], processDirectory=directory, readOnly=False)
            monitor = ProcessMonitor(readOnly=False)
            assert monitor.add_process("server", process) == True
            assert monitor.check() == True
            assert process.processPid == pid
            assert ProcessTool.find_processes_by_command(process.processCommand, directory) == [pid]

            assert monitor.stop_process("server", forceStop=True) == True
            assert ProcessTool.process_exists(pid) == False

    def test_scenario_reaction_of_a_mod(self):
        class AlertMonitor(ProcessMonitor):
            """
                example of mod: an alert is prepared when a program is given up
            """
            def __init__(self, **attributes):
                ProcessMonitor.__init__(self, **attributes)
                self.alerts = []

            def on_event(self, event):
                if isinstance(event, ProcessRestartLimitReached):
                    self.alerts.append(f"{event.subEvent}: {event.restartCount} restarts")
                    self.stop()

        monitor = AlertMonitor(maxProcessRestarts=2, monitorInterval=0.05, readOnly=False)
        monitor.add_process("broken", Process(processCommand=[*FAILING_COMMAND, "alert"], readOnly=False))
        assert monitor.start() == True
        assert monitor.wait(timeout=60) == True
        assert monitor.alerts == ["broken: 2 restarts"]
        assert monitor.get_process_state("broken") == PROCESS_ABANDONED
