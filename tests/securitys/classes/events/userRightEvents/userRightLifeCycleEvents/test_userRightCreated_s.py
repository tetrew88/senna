"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightCreated
    target = UserRightTarget()
