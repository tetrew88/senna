"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedActivateConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateConfigFile
    target = ConfigFileTarget()
