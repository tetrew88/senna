"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.programmedTaskComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskComparisonError
    target = ProgrammedTaskTarget()
