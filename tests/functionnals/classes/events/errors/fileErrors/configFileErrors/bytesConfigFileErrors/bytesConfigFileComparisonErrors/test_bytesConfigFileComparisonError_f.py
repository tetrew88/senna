"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.bytesConfigFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileComparisonError
    target = BytesConfigFileTarget()
