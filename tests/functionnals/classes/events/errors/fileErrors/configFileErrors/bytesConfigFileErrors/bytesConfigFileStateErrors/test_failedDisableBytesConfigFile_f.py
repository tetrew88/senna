"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedDisableBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableBytesConfigFile
    target = BytesConfigFileTarget()
