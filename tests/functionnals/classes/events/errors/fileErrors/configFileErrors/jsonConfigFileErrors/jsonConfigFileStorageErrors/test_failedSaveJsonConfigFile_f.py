"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedSaveJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveJsonConfigFile
    target = JsonConfigFileTarget()
