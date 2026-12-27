"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComparisonEvent
    target = SystemTarget()
