"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightAccessEvents.userRightChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightChecksumVerified
    target = UserRightTarget()
