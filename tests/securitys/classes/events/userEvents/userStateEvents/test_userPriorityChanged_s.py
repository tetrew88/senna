"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserPriorityChanged
    target = UserTarget()
