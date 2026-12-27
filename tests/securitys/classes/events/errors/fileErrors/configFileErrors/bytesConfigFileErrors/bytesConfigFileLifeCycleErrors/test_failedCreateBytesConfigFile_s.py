"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedCreateBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateBytesConfigFile
    target = BytesConfigFileTarget()
