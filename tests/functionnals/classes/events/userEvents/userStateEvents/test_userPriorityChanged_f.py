"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserPriorityChanged
    target = UserTarget()
