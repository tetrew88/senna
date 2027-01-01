"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightStateError
    target = UserRightTarget()
