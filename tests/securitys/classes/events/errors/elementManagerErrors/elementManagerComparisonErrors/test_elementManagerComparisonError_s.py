"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.elementManagerComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerComparisonError
    target = ElementManagerTarget()