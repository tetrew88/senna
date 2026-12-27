"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.incompatibleBytesFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleBytesFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleBytesFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleBytesFileComparison
    target = BytesFileTarget()
