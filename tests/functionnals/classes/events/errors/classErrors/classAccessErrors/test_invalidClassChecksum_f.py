"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.invalidClassChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidClassChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidClassChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidClassChecksum
    target = MainClassTarget()
