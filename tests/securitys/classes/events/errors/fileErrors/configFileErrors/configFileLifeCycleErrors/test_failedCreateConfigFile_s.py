"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedCreateConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateConfigFile
    target = ConfigFileTarget()
