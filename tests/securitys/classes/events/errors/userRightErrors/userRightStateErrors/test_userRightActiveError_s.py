"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightActiveError
    target = UserRightTarget()
