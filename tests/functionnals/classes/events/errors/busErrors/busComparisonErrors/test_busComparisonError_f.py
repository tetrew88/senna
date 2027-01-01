"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.busComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusComparisonError
    target = BusTarget()
