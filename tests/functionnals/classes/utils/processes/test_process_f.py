"""extra import"""
import unittest

"""core imports"""
from classes.utils.processes.process import *
from tests.commons.testHelpers.testPrograms import *

class Test_process_f(unittest.TestCase):
    """
        functional testing class of the Process

            test scenarios:
                complete life of a program
                program which crashes and is started again
                program sent to another instance of senna
    """

    def test_scenario_complete_life(self):
        process = Process(processCommand=WAITING_COMMAND, readOnly=False)

        try:
            assert process.start() == True
            assert process.suspend() == True
            assert process.resume() == True
            firstIdentity = process.processIdentity

            assert process.restart(forceStop=True) == True
            assert process.processIdentity != firstIdentity
            assert process.stop(forceStop=True) == True
            assert process.processIsRunning == False
            assert process.wait(0) == True

            # an ended program can be started again
            assert process.restart() == True
            assert process.processIsRunning == True
            assert process.processExitCode is None
        finally:
            assert process.kill() == True

    def test_scenario_crash(self):
        process = Process(processCommand=FAILING_COMMAND, readOnly=False)

        for _ in range(2):
            assert process.start() == True
            assert process.wait(30) == True
            assert process.processExitCode == 3

    def test_scenario_transmission(self):
        process = Process(processCommand=WAITING_COMMAND, readOnly=False)

        try:
            assert process.start() == True
            received = Process.__init_from_bytes__(process.to_bytes())
            assert received == process
            assert received.checksum == process.checksum

            # on the same computer, the received instance recognizes the program
            assert received.refresh() == True
            assert received.processIsRunning == True
            assert received.kill() == True

            assert process.refresh() == True
            assert process.processIsRunning == False
        finally:
            process.kill()