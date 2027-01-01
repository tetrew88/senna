"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightOperationEvents.userRightOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightOperationEvent
    target = UserRightTarget()
