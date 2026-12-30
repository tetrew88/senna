"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.exteriorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorComparisonError
    target = ExteriorTarget()