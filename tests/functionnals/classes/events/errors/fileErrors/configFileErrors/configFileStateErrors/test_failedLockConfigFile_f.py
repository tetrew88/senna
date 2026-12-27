"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedLockConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockConfigFile
    target = ConfigFileTarget()
