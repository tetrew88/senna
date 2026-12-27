"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileReadability
    target = ConfigFileTarget()
