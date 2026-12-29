"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserAccessEvent
    target = UserTarget()
