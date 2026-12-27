"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.incompatibleSystemComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleSystemComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleSystemComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleSystemComparison
    target = SystemTarget()
