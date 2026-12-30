"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.incompatibleDomicileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleDomicileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleDomicileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleDomicileComparison
    target = DomicileTarget()