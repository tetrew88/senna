"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.programmedTaskComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskComparisonError
    target = ProgrammedTaskTarget()
