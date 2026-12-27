"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedSaveJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveJsonConfigFile
    target = JsonConfigFileTarget()
