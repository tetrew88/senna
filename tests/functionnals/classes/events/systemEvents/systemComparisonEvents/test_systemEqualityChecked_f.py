"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemEqualityChecked
    target = SystemTarget()
