"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedActivateBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateBytesConfigFile
    target = BytesConfigFileTarget()
