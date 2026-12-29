"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserActiveError
    target = UserTarget()
