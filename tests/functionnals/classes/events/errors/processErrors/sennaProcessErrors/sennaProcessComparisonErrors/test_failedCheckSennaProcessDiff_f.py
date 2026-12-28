"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.failedCheckSennaProcessDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSennaProcessDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSennaProcessDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSennaProcessDiff
    target = SennaProcessTarget()
