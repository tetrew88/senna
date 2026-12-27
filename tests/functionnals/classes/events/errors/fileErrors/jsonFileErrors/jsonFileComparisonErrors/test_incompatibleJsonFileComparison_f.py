"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.incompatibleJsonFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleJsonFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleJsonFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleJsonFileComparison
    target = JsonFileTarget()
