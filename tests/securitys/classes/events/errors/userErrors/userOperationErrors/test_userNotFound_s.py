"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_userNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserNotFound
    target = UserTarget()
