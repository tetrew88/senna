"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskDiffChecked
    target = ProgrammedTaskTarget()
