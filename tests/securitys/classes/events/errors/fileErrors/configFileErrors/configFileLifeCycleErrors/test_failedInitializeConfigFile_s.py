"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedInitializeConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeConfigFile
    target = ConfigFileTarget()
