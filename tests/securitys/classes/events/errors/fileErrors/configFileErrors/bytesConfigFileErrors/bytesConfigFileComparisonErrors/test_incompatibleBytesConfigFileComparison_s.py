"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.incompatibleBytesConfigFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleBytesConfigFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleBytesConfigFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleBytesConfigFileComparison
    target = BytesConfigFileTarget()
