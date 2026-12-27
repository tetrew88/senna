"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedInspectConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectConfigFile
    target = ConfigFileTarget()
