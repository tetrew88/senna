"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserStateError
    target = UserTarget()
