"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.incompatibleApplicationComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleApplicationComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleApplicationComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleApplicationComparison
    target = ApplicationTarget()
