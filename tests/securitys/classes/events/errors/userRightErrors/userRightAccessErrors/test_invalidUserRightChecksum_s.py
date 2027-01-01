"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.invalidUserRightChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidUserRightChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidUserRightChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidUserRightChecksum
    target = UserRightTarget()
