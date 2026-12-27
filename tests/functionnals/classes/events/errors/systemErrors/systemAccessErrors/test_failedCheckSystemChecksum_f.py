"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedCheckSystemChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemChecksum
    target = SystemTarget()
