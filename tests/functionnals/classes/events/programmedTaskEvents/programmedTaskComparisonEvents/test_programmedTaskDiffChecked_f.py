"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskDiffChecked
    target = ProgrammedTaskTarget()
