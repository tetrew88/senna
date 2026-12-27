"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemEqualityChecked
    target = OperatingSystemTarget()
