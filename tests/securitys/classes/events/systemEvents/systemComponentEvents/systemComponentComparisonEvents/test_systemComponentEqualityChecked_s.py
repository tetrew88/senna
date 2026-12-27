"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentEqualityChecked
    target = SystemComponentTarget()
