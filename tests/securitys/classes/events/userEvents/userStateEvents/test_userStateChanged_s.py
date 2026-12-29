"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserStateChanged
    target = UserTarget()
