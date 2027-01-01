"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightTimeToLiveResetted
    target = UserRightTarget()
