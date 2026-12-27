"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.incompatibleLogFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleLogFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleLogFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleLogFileComparison
    target = LogFileTarget()
