"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.failedCheckSennaProcessEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSennaProcessEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSennaProcessEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSennaProcessEquality
    target = SennaProcessTarget()
