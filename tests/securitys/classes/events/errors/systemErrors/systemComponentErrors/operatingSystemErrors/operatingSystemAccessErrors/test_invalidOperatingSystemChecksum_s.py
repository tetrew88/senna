"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.invalidOperatingSystemChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidOperatingSystemChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidOperatingSystemChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidOperatingSystemChecksum
    target = OperatingSystemTarget()
