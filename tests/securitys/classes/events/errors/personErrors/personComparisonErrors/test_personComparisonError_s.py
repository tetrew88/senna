"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.personComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonComparisonError
    target = PersonTarget()
