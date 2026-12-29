"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_userTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserTimeToLiveResetted
    target = UserTarget()
