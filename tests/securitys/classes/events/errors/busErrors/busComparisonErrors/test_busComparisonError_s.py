"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.busComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusComparisonError
    target = BusTarget()
