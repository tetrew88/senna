"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.incompatibleJsonLogFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleJsonLogFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleJsonLogFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleJsonLogFileComparison
    target = JsonLogFileTarget()
