"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserReadOnlyError
    target = UserTarget()
