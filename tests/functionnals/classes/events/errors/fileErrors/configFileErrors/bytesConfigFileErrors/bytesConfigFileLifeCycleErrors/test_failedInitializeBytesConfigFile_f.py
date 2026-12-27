"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedInitializeBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeBytesConfigFile
    target = BytesConfigFileTarget()
