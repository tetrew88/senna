"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.failedCheckSennaHostDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSennaHostDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSennaHostDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSennaHostDiff
    target = SennaHostTarget()
