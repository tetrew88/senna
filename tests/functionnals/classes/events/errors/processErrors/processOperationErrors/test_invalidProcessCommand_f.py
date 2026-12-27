"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.invalidProcessCommand import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProcessCommand_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProcessCommand

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real process operation
    """

    eventClass = InvalidProcessCommand
    target = ProcessTarget()

    def test_scenario_real_process_operation(self):
        # a text could contain hidden commands: only a list is accepted
        assert ProcessTool.start_process("python main.py; valeur-secrete") == -1
        targetProcess = Process(readOnly=False)
        with self.assertRaises(TypeError):
            targetProcess.processCommand = "python main.py; valeur-secrete"

        err = InvalidProcessCommand(readOnly=False)
        assert err.set_target_from_process(targetProcess) == True

        received = InvalidProcessCommand.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.processAction == "start"
        assert received.targetProcessPid == -1