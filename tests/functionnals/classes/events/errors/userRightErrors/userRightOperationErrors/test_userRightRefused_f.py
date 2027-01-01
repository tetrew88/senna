"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightRefused import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightRefused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightRefused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightRefused
    target = UserRightTarget()
