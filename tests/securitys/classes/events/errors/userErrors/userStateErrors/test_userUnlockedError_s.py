"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserUnlockedError
    target = UserTarget()
