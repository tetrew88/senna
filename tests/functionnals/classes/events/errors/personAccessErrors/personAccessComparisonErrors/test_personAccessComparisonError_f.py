"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.personAccessComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessComparisonError
    target = PersonAccessTarget()
