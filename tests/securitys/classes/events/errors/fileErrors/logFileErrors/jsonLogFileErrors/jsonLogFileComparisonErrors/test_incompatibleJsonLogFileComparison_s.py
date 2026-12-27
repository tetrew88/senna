"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.incompatibleJsonLogFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleJsonLogFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleJsonLogFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleJsonLogFileComparison
    target = JsonLogFileTarget()
