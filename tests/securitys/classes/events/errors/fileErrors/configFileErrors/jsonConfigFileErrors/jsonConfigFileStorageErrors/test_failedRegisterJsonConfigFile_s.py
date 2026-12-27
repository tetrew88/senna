"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedRegisterJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterJsonConfigFile
    target = JsonConfigFileTarget()
