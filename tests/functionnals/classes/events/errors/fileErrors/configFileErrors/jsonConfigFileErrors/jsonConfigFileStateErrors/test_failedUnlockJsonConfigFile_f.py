"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedUnlockJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockJsonConfigFile
    target = JsonConfigFileTarget()
