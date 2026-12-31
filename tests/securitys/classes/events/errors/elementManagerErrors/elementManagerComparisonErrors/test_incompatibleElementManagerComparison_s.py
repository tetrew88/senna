"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.incompatibleElementManagerComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleElementManagerComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleElementManagerComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleElementManagerComparison
    target = ElementManagerTarget()