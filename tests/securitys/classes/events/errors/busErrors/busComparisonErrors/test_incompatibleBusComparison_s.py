"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.incompatibleBusComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleBusComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleBusComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleBusComparison
    target = BusTarget()
