"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.modComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModComparisonError
    target = ModTarget()
