"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.sennaProcessComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessComparisonError
    target = SennaProcessTarget()
