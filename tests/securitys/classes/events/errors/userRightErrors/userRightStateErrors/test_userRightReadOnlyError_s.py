"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightReadOnlyError
    target = UserRightTarget()
