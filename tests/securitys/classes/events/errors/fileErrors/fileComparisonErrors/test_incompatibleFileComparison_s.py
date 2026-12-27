"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.incompatibleFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleFileComparison
    target = FileTarget()
