"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.failedCheckChildModeChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckChildModeChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckChildModeChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckChildModeChecksum
    target = ChildModeTarget()
