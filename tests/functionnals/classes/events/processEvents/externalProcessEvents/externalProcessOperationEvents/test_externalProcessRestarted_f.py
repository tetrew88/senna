"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessRestarted import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND, start_external_program

class Test_externalProcessRestarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessRestarted

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = ExternalProcessRestarted
    target = ExternalProcessTarget()


    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.processIsRunning == True
        oldIdentity = targetProcess.processIdentity

        evt = ExternalProcessRestarted(oldProcessPid=targetProcess.processPid, readOnly=False)
        assert targetProcess.restart(forceStop=True) == False
        assert targetProcess.kill() == True
        targetProcess.processPid = start_external_program(WAITING_COMMAND)
        assert evt.set_target_from_process(targetProcess) == True

        received = ExternalProcessRestarted.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "restart"
        assert ProcessTool.process_exists(received.oldProcessPid, oldIdentity) == False
        assert ProcessTool.process_exists(received.targetProcessPid) == True
