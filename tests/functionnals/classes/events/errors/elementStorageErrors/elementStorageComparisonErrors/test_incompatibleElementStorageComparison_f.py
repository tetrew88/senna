"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.incompatibleElementStorageComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleElementStorageComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleElementStorageComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleElementStorageComparison
    target = ElementStorageTarget()