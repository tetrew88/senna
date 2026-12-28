"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.failedCheckSennaProcessEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSennaProcessEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSennaProcessEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSennaProcessEquality
    target = SennaProcessTarget()
