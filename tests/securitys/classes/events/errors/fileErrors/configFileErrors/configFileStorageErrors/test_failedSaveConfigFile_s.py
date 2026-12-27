"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedSaveConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveConfigFile
    target = ConfigFileTarget()
