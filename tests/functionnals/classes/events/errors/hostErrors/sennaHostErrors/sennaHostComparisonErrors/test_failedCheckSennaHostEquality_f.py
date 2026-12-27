"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.failedCheckSennaHostEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSennaHostEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSennaHostEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSennaHostEquality
    target = SennaHostTarget()
