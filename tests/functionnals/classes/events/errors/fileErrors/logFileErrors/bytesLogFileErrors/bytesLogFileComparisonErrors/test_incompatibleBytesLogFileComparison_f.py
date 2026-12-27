"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.incompatibleBytesLogFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleBytesLogFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleBytesLogFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleBytesLogFileComparison
    target = BytesLogFileTarget()
