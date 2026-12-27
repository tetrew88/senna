"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.incompatibleBytesFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleBytesFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleBytesFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleBytesFileComparison
    target = BytesFileTarget()
