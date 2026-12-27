"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedDisableConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableConfigFile
    target = ConfigFileTarget()
