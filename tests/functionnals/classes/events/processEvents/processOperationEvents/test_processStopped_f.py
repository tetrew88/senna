"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processStopped import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

class Test_processStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessStopped

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ProcessStopped
    target = ProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = Process(processCommand=WAITING_COMMAND, readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.start() == True
        assert targetProcess.stop(forceStop=True) == True

        evt = ProcessStopped(readOnly=False)
        assert evt.set_target_from_process(targetProcess) == True

        # the program is ended, but the event still tells which program it was
        received = ProcessStopped.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "stop"
        assert received.targetProcessPid == targetProcess.processPid
        assert received.targetProcessName == targetProcess.processName
        assert received.targetProcessStatus == ""