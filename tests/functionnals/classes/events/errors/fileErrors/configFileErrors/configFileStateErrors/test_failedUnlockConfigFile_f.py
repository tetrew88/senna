"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedUnlockConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockConfigFile
    target = ConfigFileTarget()
