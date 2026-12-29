"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserStateEvent
    target = UserTarget()
