"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightError
    target = UserRightTarget()
