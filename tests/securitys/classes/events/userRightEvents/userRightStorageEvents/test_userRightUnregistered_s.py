"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightUnregistered
    target = UserRightTarget()
