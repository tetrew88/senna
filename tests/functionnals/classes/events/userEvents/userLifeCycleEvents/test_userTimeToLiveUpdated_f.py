"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserTimeToLiveUpdated
    target = UserTarget()
