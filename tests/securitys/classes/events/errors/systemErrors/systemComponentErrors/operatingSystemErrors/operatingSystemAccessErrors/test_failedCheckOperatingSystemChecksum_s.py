"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedCheckOperatingSystemChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckOperatingSystemChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckOperatingSystemChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckOperatingSystemChecksum
    target = OperatingSystemTarget()
