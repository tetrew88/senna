"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.failedCheckUserChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserChecksum
    target = UserTarget()
