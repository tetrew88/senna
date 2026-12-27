"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.systemComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComparisonError
    target = SystemTarget()
