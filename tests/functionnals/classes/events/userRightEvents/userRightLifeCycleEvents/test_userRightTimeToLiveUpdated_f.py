"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightTimeToLiveUpdated
    target = UserRightTarget()
