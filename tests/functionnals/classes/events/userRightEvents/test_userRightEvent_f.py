"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightEvent
    target = UserRightTarget()
