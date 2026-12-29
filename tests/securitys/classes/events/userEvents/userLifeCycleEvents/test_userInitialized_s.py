"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserInitialized
    target = UserTarget()
