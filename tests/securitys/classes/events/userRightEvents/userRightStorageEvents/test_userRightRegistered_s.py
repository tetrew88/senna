"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightRegistered
    target = UserRightTarget()
