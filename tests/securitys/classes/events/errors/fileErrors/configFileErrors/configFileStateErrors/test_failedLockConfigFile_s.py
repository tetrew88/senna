"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedLockConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockConfigFile
    target = ConfigFileTarget()
