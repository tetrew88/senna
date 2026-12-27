"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedDisableConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableConfigFile
    target = ConfigFileTarget()
