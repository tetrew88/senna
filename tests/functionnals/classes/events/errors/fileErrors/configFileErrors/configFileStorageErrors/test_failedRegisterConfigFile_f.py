"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedRegisterConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterConfigFile
    target = ConfigFileTarget()
