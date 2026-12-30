"""extra import"""
import unittest

"""core imports"""
from classes.utils.processes.mainProcess import *
from tests.commons.testHelpers.testPrograms import *

class Test_mainProcess_f(unittest.TestCase):
    """
        functional testing class of the MainProcess

            test scenarios:
                program which starts another one
                serialization pipeline
    """

    def test_scenario_child_program(self):
        mainProcess = MainProcess(readOnly=False)
        child = Process(processCommand=WAITING_COMMAND, readOnly=False)

        try:
            assert child.start() == True
            assert mainProcess.refresh() == True
            assert child.processPid in mainProcess.processChildrenPids
            assert child.processParentPid == mainProcess.processPid
        finally:
            assert child.kill() == True

        assert mainProcess.refresh() == True
        assert child.processPid not in mainProcess.processChildrenPids

    def test_scenario_serialization_pipeline(self):
        source = MainProcess(id=5, readOnly=False)
        received = MainProcess.__init_from_bytes__(source.to_bytes())
        assert received == source

        target = MainProcess(readOnly=False)
        assert target.from_json(source.to_json()) == True
        assert target == source
        assert source.clone().uuid != source.uuid