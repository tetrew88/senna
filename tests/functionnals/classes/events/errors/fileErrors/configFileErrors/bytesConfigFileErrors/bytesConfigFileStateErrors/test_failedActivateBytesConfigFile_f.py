"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedActivateBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateBytesConfigFile
    target = BytesConfigFileTarget()
