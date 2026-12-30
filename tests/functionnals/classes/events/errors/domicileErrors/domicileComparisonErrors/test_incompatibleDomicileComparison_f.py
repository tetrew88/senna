"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.incompatibleDomicileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleDomicileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleDomicileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleDomicileComparison
    target = DomicileTarget()