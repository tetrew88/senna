"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemDiffChecked
    target = OperatingSystemTarget()
