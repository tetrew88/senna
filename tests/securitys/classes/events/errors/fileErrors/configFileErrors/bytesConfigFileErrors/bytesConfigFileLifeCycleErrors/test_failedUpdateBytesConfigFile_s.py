"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedUpdateBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFile
    target = BytesConfigFileTarget()
