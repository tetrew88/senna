"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_userNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserNotFound
    target = UserTarget()
