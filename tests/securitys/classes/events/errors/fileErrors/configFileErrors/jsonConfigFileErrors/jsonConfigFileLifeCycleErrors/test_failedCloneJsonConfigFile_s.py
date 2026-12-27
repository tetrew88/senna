"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedCloneJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneJsonConfigFile
    target = JsonConfigFileTarget()
