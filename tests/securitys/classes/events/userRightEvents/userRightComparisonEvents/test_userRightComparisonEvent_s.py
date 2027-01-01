"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightComparisonEvent
    target = UserRightTarget()
