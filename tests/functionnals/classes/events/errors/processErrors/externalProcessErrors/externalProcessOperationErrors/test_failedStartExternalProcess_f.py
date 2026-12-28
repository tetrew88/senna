"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedStartExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartExternalProcess

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = FailedStartExternalProcess
    target = ExternalProcessTarget()

    def test_scenario_real_process_operation(self):
        targetProcess = ExternalProcess(processCommand=["programme-absent", "valeur-secrete"], readOnly=False)
        assert targetProcess.start() == False

        err = FailedStartExternalProcess(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        # the name of the program is given, its arguments are never given
        received = FailedStartExternalProcess.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "start"
        assert received.targetProcessPid == -1
        assert received.targetProcessName == "programme-absent"
        assert "valeur-secrete" not in err.to_json()
