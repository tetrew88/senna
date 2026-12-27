"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileWritability
    target = ConfigFileTarget()
