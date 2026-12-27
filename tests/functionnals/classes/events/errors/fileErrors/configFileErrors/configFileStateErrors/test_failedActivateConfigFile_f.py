"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedActivateConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateConfigFile
    target = ConfigFileTarget()
