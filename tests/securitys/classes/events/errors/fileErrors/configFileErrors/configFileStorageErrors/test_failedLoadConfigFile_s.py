"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedLoadConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadConfigFile
    target = ConfigFileTarget()
