"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.incompatibleProcessComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleProcessComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleProcessComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleProcessComparison
    target = ProcessTarget()
