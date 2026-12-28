"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.applicationComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationComparisonError
    target = ApplicationTarget()
