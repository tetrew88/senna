"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.incompatibleElementStorageComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleElementStorageComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleElementStorageComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleElementStorageComparison
    target = ElementStorageTarget()