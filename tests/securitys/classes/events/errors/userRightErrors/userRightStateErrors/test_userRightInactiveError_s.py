"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightInactiveError
    target = UserRightTarget()
