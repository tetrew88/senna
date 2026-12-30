"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.incompatibleExteriorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleExteriorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleExteriorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleExteriorComparison
    target = ExteriorTarget()