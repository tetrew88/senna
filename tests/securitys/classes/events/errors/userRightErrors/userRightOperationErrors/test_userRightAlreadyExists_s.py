"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightAlreadyExists
    target = UserRightTarget()
