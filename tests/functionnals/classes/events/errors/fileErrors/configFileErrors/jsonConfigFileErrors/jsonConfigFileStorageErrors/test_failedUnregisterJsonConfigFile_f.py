"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedUnregisterJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterJsonConfigFile
    target = JsonConfigFileTarget()
