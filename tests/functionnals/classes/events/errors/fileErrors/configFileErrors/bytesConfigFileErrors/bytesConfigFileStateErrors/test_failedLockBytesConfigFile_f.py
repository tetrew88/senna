"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedLockBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockBytesConfigFile
    target = BytesConfigFileTarget()
