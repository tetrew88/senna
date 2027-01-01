"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightTimeToLiveUpdated
    target = UserRightTarget()
