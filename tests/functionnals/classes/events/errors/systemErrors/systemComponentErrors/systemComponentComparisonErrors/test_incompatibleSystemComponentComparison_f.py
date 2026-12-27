"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.incompatibleSystemComponentComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleSystemComponentComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleSystemComponentComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleSystemComponentComparison
    target = SystemComponentTarget()
