"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedUnlockBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockBytesConfigFile
    target = BytesConfigFileTarget()
