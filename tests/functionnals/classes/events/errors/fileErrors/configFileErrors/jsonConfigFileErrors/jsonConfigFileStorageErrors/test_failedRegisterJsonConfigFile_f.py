"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedRegisterJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterJsonConfigFile
    target = JsonConfigFileTarget()
