"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.invalidSystemChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSystemChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSystemChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSystemChecksum
    target = SystemTarget()
