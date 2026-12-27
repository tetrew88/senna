"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemDiffChecked
    target = OperatingSystemTarget()
