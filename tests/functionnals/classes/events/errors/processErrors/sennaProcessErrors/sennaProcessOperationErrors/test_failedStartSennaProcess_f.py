"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedStartSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartSennaProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedStartSennaProcess
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = SennaProcess(processCommand=["programme-absent", "valeur-secrete"], readOnly=False)
        assert targetProcess.start() == False

        err = FailedStartSennaProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        # the name of the program is given, its arguments are never given
        received = FailedStartSennaProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "start"
        assert received.targetProcessPid == -1
        assert received.targetProcessName == "programme-absent"
        assert "valeur-secrete" not in err.to_json()
