"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModComparisonEvent
    target = ModTarget()
