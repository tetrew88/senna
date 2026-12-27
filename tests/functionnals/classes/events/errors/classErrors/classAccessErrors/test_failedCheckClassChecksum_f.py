"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedCheckClassChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckClassChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckClassChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckClassChecksum
    target = MainClassTarget()
