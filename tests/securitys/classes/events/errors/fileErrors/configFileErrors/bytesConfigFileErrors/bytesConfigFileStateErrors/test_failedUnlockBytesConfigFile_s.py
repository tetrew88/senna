"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedUnlockBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockBytesConfigFile
    target = BytesConfigFileTarget()
