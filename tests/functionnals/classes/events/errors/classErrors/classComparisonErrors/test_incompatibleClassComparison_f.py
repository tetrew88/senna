"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.incompatibleClassComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleClassComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleClassComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleClassComparison
    target = MainClassTarget()
