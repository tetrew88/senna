"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserLockedError
    target = UserTarget()
