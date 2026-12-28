"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.modComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModComparisonError
    target = ModTarget()
