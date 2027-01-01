"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightTimeToLiveResetted
    target = UserRightTarget()
