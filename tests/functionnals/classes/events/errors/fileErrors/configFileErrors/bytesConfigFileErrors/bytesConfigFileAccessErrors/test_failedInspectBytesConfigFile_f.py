"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedInspectBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectBytesConfigFile
    target = BytesConfigFileTarget()
