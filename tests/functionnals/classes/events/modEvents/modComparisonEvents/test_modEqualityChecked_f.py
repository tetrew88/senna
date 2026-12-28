"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModEqualityChecked
    target = ModTarget()
