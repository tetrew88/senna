"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.failedCheckExteriorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExteriorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExteriorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExteriorEquality
    target = ExteriorTarget()