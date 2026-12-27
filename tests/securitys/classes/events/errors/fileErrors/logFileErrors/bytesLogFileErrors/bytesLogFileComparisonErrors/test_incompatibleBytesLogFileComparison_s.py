"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.incompatibleBytesLogFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleBytesLogFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleBytesLogFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleBytesLogFileComparison
    target = BytesLogFileTarget()
