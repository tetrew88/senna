"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerComparisonEvents.programmedTaskManagerDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerDiffChecked
    target = ProgrammedTaskManagerTarget()
