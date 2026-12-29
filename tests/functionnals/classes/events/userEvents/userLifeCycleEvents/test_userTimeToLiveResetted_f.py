"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_userTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserTimeToLiveResetted
    target = UserTarget()
