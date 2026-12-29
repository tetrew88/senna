"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserTimeToLiveUpdated
    target = UserTarget()
