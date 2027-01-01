"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightUnlockedError
    target = UserRightTarget()
