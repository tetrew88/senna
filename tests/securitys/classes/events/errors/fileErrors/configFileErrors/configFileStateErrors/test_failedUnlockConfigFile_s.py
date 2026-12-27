"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedUnlockConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockConfigFile
    target = ConfigFileTarget()
