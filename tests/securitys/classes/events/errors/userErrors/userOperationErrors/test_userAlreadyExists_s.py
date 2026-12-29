"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_userAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserAlreadyExists
    target = UserTarget()
