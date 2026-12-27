"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedDisableBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableBytesConfigFile
    target = BytesConfigFileTarget()
