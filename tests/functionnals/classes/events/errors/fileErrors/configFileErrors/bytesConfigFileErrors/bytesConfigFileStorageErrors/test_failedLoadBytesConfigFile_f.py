"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedLoadBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadBytesConfigFile
    target = BytesConfigFileTarget()
