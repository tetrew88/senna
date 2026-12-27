"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedSaveConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveConfigFile
    target = ConfigFileTarget()
