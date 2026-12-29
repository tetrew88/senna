"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserInactiveError
    target = UserTarget()
