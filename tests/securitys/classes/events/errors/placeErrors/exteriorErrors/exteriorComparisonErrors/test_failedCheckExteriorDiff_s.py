"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.failedCheckExteriorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExteriorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExteriorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExteriorDiff
    target = ExteriorTarget()