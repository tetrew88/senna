"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessDiffChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real processs comparison
    """

    eventClass = ProcessDiffChecked
    target = ProcessTarget()

    def test_scenario_real_difference(self):
        source = Process(processPid=ProcessTool.get_current_process_pid(), processCommand=["python", "valeur-secrete"], readOnly=False)
        other = source.clone()
        source.processDirectory = "other directory"

        evt = ProcessDiffChecked(readOnly=False)
        assert evt.compare_instances(source, other) == True
        assert evt.isEqual == False
        assert evt.differences["processDirectory"]["old"] == "other directory"

        # the command of the program is never in the event
        assert "valeur-secrete" not in evt.to_json()
        assert ProcessDiffChecked.__init_from_bytes__(evt.to_bytes()) == evt