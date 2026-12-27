"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedUnregisterBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterBytesConfigFile
    target = BytesConfigFileTarget()
