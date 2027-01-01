"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.incompatibleBusComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleBusComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleBusComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleBusComparison
    target = BusTarget()
