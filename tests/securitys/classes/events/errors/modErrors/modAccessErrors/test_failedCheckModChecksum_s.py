"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.failedCheckModChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckModChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckModChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckModChecksum
    target = ModTarget()
