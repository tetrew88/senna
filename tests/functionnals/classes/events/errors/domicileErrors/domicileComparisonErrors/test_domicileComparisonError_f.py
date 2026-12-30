"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.domicileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileComparisonError
    target = DomicileTarget()