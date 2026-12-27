"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedDeleteJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteJsonConfigFile
    target = JsonConfigFileTarget()
