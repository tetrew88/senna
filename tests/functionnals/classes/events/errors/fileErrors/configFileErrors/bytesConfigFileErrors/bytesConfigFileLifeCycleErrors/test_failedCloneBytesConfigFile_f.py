"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedCloneBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneBytesConfigFile
    target = BytesConfigFileTarget()
