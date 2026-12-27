"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileExecutability
    target = ConfigFileTarget()
