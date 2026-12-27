"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileCompleteness_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileCompleteness

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileCompleteness
    target = ConfigFileTarget()
