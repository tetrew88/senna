"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.userRightAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightAccessDenied
    target = UserRightTarget()
