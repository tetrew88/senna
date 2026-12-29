"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserInitialized
    target = UserTarget()
