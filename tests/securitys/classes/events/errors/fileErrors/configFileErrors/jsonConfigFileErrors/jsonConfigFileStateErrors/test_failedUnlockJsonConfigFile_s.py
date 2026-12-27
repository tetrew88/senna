"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedUnlockJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockJsonConfigFile
    target = JsonConfigFileTarget()
