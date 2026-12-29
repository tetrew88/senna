"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserUnlockedError
    target = UserTarget()
