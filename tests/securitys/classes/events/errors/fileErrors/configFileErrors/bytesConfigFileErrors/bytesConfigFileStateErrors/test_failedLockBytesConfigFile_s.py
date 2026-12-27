"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedLockBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockBytesConfigFile
    target = BytesConfigFileTarget()
