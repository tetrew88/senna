"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.incompatibleSennaProcessComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleSennaProcessComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleSennaProcessComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleSennaProcessComparison
    target = SennaProcessTarget()
