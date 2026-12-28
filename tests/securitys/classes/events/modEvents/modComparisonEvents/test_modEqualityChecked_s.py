"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModEqualityChecked
    target = ModTarget()
