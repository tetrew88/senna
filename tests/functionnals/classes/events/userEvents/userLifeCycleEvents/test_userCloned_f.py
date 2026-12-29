"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_userCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserCloned
    target = UserTarget()
