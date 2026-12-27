"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedInspectBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectBytesConfigFile
    target = BytesConfigFileTarget()
