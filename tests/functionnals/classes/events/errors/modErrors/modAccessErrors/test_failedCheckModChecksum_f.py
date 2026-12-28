"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.failedCheckModChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckModChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckModChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckModChecksum
    target = ModTarget()
