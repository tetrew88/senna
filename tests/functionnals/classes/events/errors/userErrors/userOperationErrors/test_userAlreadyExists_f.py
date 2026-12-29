"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_userAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserAlreadyExists
    target = UserTarget()
