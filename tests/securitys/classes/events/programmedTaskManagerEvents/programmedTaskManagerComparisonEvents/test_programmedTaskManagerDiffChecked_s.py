"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerComparisonEvents.programmedTaskManagerDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerDiffChecked
    target = ProgrammedTaskManagerTarget()
