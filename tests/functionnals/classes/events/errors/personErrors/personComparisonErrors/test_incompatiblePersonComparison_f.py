"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.incompatiblePersonComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatiblePersonComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatiblePersonComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatiblePersonComparison
    target = PersonTarget()
