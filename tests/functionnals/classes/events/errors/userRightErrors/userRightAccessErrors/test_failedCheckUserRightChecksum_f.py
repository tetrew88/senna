"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.failedCheckUserRightChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserRightChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserRightChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserRightChecksum
    target = UserRightTarget()
