"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedRegisterConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterConfigFile
    target = ConfigFileTarget()
