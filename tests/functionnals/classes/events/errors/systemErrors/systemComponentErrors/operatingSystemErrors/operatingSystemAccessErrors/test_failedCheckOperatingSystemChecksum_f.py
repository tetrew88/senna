"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedCheckOperatingSystemChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckOperatingSystemChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckOperatingSystemChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckOperatingSystemChecksum
    target = OperatingSystemTarget()
