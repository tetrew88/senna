"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.invalidSennaProcessCommand import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSennaProcessCommand_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSennaProcessCommand

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = InvalidSennaProcessCommand
    target = SennaProcessTarget()

    def test_scenario_real_process_operation(self):
        # a text could contain hidden commands: only a list is accepted
        assert ProcessTool.start_process("python main.py; valeur-secrete") == -1
        targetProcess = SennaProcess(readOnly=False)
        with self.assertRaises(TypeError):
            targetProcess.processCommand = "python main.py; valeur-secrete"

        err = InvalidSennaProcessCommand(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = InvalidSennaProcessCommand.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "start"
        assert received.targetProcessPid == -1
