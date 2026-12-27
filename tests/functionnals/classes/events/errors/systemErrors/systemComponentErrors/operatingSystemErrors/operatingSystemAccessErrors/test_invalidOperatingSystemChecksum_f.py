"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.invalidOperatingSystemChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidOperatingSystemChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidOperatingSystemChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidOperatingSystemChecksum
    target = OperatingSystemTarget()
