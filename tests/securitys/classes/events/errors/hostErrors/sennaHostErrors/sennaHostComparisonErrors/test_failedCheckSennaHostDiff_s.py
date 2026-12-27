"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.failedCheckSennaHostDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSennaHostDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSennaHostDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSennaHostDiff
    target = SennaHostTarget()
