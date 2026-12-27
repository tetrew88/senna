"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.bytesConfigFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileComparisonError
    target = BytesConfigFileTarget()
