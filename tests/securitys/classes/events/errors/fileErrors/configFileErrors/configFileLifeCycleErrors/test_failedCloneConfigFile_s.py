"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedCloneConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneConfigFile
    target = ConfigFileTarget()
