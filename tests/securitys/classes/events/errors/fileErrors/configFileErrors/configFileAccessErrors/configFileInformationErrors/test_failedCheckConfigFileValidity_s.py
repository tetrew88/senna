"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileValidity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileValidity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileValidity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileValidity
    target = ConfigFileTarget()
