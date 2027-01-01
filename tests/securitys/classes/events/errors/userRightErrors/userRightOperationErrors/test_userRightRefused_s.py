"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightRefused import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightRefused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightRefused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightRefused
    target = UserRightTarget()
