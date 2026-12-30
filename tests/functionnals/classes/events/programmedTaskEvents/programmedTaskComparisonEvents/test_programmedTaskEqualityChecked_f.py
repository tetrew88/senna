"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskEqualityChecked
    target = ProgrammedTaskTarget()
