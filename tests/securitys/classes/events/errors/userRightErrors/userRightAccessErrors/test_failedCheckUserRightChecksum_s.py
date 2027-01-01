"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.failedCheckUserRightChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserRightChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserRightChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserRightChecksum
    target = UserRightTarget()
