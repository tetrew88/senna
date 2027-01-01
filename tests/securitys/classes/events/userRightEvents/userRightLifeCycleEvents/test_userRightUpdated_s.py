"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightUpdated
    target = UserRightTarget()
