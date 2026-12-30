"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.failedCheckExteriorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExteriorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExteriorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExteriorDiff
    target = ExteriorTarget()