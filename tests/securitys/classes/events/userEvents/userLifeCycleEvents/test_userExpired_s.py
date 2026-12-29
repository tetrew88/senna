"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_userExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserExpired
    target = UserTarget()
