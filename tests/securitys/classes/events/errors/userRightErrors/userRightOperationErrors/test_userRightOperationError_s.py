"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightOperationError
    target = UserRightTarget()
