"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightAccessEvents.userRightChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightChecksumVerified
    target = UserRightTarget()
