"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.bytesFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileComparisonError
    target = BytesFileTarget()
