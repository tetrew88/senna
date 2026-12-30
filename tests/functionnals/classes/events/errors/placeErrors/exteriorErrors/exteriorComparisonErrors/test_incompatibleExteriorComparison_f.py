"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.incompatibleExteriorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleExteriorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleExteriorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleExteriorComparison
    target = ExteriorTarget()