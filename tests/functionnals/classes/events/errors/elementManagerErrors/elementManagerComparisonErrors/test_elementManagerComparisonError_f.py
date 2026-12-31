"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.elementManagerComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerComparisonError
    target = ElementManagerTarget()