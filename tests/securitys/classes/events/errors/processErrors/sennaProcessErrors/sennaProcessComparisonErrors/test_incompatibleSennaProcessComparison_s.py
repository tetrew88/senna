"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.incompatibleSennaProcessComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleSennaProcessComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleSennaProcessComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleSennaProcessComparison
    target = SennaProcessTarget()
