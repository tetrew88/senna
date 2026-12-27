"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedCreateBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateBytesConfigFile
    target = BytesConfigFileTarget()
