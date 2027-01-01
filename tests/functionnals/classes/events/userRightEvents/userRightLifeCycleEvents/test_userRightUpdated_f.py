"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightUpdated
    target = UserRightTarget()
