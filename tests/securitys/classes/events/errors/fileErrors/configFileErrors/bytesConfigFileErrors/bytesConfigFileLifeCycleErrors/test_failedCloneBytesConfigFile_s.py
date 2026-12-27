"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedCloneBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneBytesConfigFile
    target = BytesConfigFileTarget()
