"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedCheckClassChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckClassChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckClassChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckClassChecksum
    target = MainClassTarget()
