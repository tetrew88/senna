"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.failedCheckExteriorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExteriorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExteriorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExteriorEquality
    target = ExteriorTarget()