"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserInactiveError
    target = UserTarget()
