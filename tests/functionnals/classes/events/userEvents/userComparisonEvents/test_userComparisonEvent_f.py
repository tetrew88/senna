"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserComparisonEvent
    target = UserTarget()
