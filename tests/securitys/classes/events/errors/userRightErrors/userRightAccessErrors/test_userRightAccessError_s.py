"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.userRightAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightAccessError
    target = UserRightTarget()
