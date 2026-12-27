"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.incompatibleFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleFileComparison
    target = FileTarget()
