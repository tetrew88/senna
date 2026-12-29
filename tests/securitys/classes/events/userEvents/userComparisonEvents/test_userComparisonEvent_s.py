"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserComparisonEvent
    target = UserTarget()
