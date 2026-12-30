"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.programmedTaskManagerComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerComparisonError
    target = ProgrammedTaskManagerTarget()
