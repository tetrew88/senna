"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.incompatibleElementManagerComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleElementManagerComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleElementManagerComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleElementManagerComparison
    target = ElementManagerTarget()