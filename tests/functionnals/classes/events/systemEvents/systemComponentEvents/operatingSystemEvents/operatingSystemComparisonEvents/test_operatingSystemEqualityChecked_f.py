"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemEqualityChecked
    target = OperatingSystemTarget()
