"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightNotFound
    target = UserRightTarget()
