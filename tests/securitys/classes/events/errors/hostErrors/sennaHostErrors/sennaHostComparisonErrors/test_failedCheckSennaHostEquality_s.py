"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.failedCheckSennaHostEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSennaHostEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSennaHostEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSennaHostEquality
    target = SennaHostTarget()
