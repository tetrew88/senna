"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedUpdateJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFile
    target = JsonConfigFileTarget()
