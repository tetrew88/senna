"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.incompatibleBytesConfigFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleBytesConfigFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleBytesConfigFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleBytesConfigFileComparison
    target = BytesConfigFileTarget()
