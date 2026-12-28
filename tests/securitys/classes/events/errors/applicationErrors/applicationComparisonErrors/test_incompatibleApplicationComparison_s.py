"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.incompatibleApplicationComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleApplicationComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleApplicationComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleApplicationComparison
    target = ApplicationTarget()
