"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedUnregisterConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterConfigFile
    target = ConfigFileTarget()
