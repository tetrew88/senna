"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.bytesFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileComparisonError
    target = BytesFileTarget()
