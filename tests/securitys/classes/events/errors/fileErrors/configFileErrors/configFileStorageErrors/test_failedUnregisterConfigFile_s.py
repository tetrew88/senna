"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedUnregisterConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterConfigFile
    target = ConfigFileTarget()
