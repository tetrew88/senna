"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedLockJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockJsonConfigFile
    target = JsonConfigFileTarget()
