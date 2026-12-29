"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_userExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserExpired
    target = UserTarget()
