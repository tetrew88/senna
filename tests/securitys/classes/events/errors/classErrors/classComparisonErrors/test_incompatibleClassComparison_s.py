"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.incompatibleClassComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleClassComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleClassComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleClassComparison
    target = MainClassTarget()
