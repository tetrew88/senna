"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.incompatibleLogFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleLogFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleLogFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleLogFileComparison
    target = LogFileTarget()
