"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightLockedError
    target = UserRightTarget()
