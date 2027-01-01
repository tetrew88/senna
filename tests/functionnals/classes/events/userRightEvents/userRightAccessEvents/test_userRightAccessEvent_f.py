"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightAccessEvents.userRightAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightAccessEvent
    target = UserRightTarget()
