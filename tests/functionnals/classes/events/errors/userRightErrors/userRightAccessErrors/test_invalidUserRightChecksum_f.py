"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.invalidUserRightChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidUserRightChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidUserRightChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidUserRightChecksum
    target = UserRightTarget()
