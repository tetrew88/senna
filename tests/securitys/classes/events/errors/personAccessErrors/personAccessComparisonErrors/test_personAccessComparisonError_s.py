"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.personAccessComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessComparisonError
    target = PersonAccessTarget()
