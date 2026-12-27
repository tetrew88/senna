"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedLoadJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadJsonConfigFile
    target = JsonConfigFileTarget()
