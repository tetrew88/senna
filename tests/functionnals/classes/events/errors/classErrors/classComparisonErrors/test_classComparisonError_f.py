"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.classComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassComparisonError
    target = MainClassTarget()
