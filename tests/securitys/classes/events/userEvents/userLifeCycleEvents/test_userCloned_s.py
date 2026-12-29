"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_userCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserCloned
    target = UserTarget()
