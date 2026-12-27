"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemComparisonEvent
    target = OperatingSystemTarget()
