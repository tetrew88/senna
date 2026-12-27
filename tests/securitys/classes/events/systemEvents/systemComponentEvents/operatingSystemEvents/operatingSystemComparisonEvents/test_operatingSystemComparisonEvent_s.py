"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemComparisonEvent
    target = OperatingSystemTarget()
