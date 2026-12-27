"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileExistence
    target = ConfigFileTarget()
