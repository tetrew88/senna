"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerComparisonEvents.programmedTaskManagerEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerEqualityChecked
    target = ProgrammedTaskManagerTarget()
