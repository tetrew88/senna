"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedCheckSystemChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemChecksum
    target = SystemTarget()
