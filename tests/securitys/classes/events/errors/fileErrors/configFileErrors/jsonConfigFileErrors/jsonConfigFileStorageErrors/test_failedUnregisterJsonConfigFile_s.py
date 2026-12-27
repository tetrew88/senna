"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedUnregisterJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterJsonConfigFile
    target = JsonConfigFileTarget()
