"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemEqualityChecked
    target = SystemTarget()
