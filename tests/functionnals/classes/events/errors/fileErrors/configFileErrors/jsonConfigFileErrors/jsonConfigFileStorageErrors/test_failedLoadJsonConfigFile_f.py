"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedLoadJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadJsonConfigFile
    target = JsonConfigFileTarget()
