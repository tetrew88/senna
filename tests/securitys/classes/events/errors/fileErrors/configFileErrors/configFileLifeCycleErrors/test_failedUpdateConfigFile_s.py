"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedUpdateConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFile
    target = ConfigFileTarget()
