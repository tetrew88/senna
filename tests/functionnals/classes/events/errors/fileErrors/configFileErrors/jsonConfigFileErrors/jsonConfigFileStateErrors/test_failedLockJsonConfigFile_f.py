"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedLockJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockJsonConfigFile
    target = JsonConfigFileTarget()
