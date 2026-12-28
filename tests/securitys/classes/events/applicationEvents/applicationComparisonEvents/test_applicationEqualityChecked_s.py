"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationComparisonEvents.applicationEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationEqualityChecked
    target = ApplicationTarget()
