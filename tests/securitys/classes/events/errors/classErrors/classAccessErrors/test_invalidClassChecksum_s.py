"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.invalidClassChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidClassChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidClassChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidClassChecksum
    target = MainClassTarget()
