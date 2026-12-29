"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserOperationEvent
    target = UserTarget()
