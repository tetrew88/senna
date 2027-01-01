"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightComparisonEvent
    target = UserRightTarget()
