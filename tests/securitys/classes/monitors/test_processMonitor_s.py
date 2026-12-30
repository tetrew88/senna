"""extra import"""
import os
import tempfile
import threading
import unittest

"""core imports"""
from classes.monitors.processMonitor import *
from tests.commons.testHelpers.testPrograms import *

class Test_processMonitor_s(unittest.TestCase):
    """
        security testing class of the ProcessMonitor

            test scenarios:
                1. The command of a program is never in the log, the events or the saved monitor
                2. Only the watched programs are touched
                3. Another program which received the same number is never taken for the watched program
                4. senna itself can not be stopped by its monitor
                5. A program which crashes without end is given up
                6. Programs added and removed by several threads during the checks
    """

    def test_security_secret_command(self):
        with tempfile.TemporaryDirectory() as directory:
            events = []
            monitor = ProcessMonitor(maxProcessRestarts=1, logFilePath=os.path.join(directory, "monitor.log"), readOnly=False)
            monitor.on_event = events.append
            process = Process(processCommand=[*FAILING_COMMAND, "--password=valeur-secrete"], readOnly=False)
            monitor.add_process("server", process)
            monitor.add_process("absent", Process(processCommand=["programme-absent", "valeur-secrete"], readOnly=False))

            for number in range(4):
                monitor.check()
                ProcessTool.wait_process(process.processPid, process.processIdentity, 30)

            with open(monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
                exported = [logFile.read(), monitor.to_json(), str(monitor), *[event.to_json() for event in events], *[str(event) for event in events]]

            assert len(events) > 8
            for text in exported:
                assert "valeur-secrete" not in text

    def test_security_other_programs(self):
        # same program, not given to the monitor
        other = Process(processCommand=[*WAITING_COMMAND, "not-watched"], readOnly=False)
        watched = Process(processCommand=[*WAITING_COMMAND, "watched"], readOnly=False)
        self.addCleanup(other.kill)
        self.addCleanup(watched.kill)
        assert other.start() == True

        monitor = ProcessMonitor(readOnly=False)
        monitor.add_process("server", watched)
        assert monitor.check() == True
        assert watched.processPid != other.processPid
        assert monitor.restart_process("server", forceStop=True) == True
        assert monitor.stop_process("server", forceStop=True) == True

        other.refresh()
        assert other.processIsRunning == True

    def test_security_number_given_to_another_program(self):
        # number of the program which executes the tests, with the identity of an ended program
        data = Process(processPid=ProcessTool.get_current_process_pid()).to_dict() | {"processIdentity": "old identity", "readOnly": False}
        process = Process.__init_from_dict__(data)
        monitor = ProcessMonitor(maxProcessRestarts=0, readOnly=False)
        monitor.add_process("server", process)

        assert monitor.get_process_state("server") == PROCESS_WAITING
        assert monitor.stop_process("server", forceStop=True) == True
        assert ProcessTool.process_exists(ProcessTool.get_current_process_pid()) == True

    def test_security_senna_itself(self):
        monitor = ProcessMonitor(readOnly=False)
        monitor.add_process("senna", Process(processPid=ProcessTool.get_current_process_pid(), readOnly=False))
        assert monitor.stop_process("senna", timeout=0.1, forceStop=True) == False
        assert monitor.restart_process("senna", timeout=0.1, forceStop=True) == False
        assert monitor.check() == True

    def test_security_crash_without_end(self):
        monitor = ProcessMonitor(maxProcessRestarts=3, readOnly=False)
        started = []
        monitor.on_event = lambda event: started.append(event) if isinstance(event, (ProcessStarted, ProcessRestarted)) else None
        process = Process(processCommand=[*FAILING_COMMAND, "without-end"], readOnly=False)
        monitor.add_process("server", process)

        for number in range(10):
            monitor.check()
            ProcessTool.wait_process(process.processPid, process.processIdentity, 30)

        assert len(started) == 4
        assert monitor.get_process_state("server") == PROCESS_ABANDONED

    def test_security_several_threads(self):
        monitor = ProcessMonitor(monitorInterval=0.001, readOnly=False)
        errors = []

        def add_and_remove(number: int):
            try:
                for index in range(20):
                    name = f"{number}-{index}"
                    assert monitor.add_process(name, Process(processCommand=["programme-absent"], readOnly=False)) == True
                    assert monitor.get_process(name) is not None
                    assert monitor.get_process_state(name) != ""
                    assert monitor.monitorRunningProcessCount == 0
                    assert monitor.remove_process(name) == True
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
        assert monitor.monitorProcessCount == 0
