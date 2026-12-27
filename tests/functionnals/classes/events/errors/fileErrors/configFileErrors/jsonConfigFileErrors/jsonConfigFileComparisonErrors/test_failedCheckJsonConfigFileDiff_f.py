"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.failedCheckJsonConfigFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonConfigFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonConfigFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonConfigFileDiff
    target = JsonConfigFileTarget()
