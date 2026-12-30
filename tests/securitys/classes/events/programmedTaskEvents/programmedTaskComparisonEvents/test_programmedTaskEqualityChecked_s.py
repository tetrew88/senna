"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskEqualityChecked
    target = ProgrammedTaskTarget()
