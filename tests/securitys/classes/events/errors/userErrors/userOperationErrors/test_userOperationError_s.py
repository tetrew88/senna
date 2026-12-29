"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserOperationError
    target = UserTarget()
