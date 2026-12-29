"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserStateChanged
    target = UserTarget()
