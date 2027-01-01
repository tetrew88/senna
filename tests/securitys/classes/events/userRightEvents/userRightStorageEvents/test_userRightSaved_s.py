"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightSaved
    target = UserRightTarget()
