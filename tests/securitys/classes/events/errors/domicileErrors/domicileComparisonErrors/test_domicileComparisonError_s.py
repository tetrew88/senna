"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.domicileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileComparisonError
    target = DomicileTarget()