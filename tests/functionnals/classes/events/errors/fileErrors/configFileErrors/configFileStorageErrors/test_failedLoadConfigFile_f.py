"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedLoadConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadConfigFile
    target = ConfigFileTarget()
