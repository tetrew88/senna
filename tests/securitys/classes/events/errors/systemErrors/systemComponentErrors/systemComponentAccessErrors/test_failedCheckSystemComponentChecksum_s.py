"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedCheckSystemComponentChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemComponentChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemComponentChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemComponentChecksum
    target = SystemComponentTarget()
