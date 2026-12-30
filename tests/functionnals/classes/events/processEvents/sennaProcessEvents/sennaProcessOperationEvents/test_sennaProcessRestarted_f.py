"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessRestarted import *
from tests.commons.commonTargetEventTests_f import *
from tests.commons.testHelpers.testPrograms import WAITING_COMMAND

class Test_sennaProcessRestarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessRestarted

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = SennaProcessRestarted
    target = SennaProcessTarget()


    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=WAITING_COMMAND, readOnly=False)
        self.addCleanup(targetProcess.kill)
        assert targetProcess.start() == True
        oldIdentity = targetProcess.processIdentity

        evt = SennaProcessRestarted(oldProcessPid=targetProcess.processPid, readOnly=False)
        assert targetProcess.restart(forceStop=True) == True
        assert evt.set_target_from_process(targetProcess) == True

        received = SennaProcessRestarted.__init_from_bytes__(evt.to_bytes())
        assert received == evt
        assert received.processAction == "restart"
        assert ProcessTool.process_exists(received.oldProcessPid, oldIdentity) == False
        assert ProcessTool.process_exists(received.targetProcessPid) == True
