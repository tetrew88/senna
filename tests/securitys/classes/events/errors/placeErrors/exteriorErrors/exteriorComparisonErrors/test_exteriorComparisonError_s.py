"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.exteriorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorComparisonError
    target = ExteriorTarget()