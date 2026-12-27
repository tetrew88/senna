"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedUpdateBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesConfigFile
    target = BytesConfigFileTarget()
