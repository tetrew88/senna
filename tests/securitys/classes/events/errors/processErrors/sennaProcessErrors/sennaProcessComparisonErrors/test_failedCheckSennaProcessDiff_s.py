"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.failedCheckSennaProcessDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSennaProcessDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSennaProcessDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSennaProcessDiff
    target = SennaProcessTarget()
