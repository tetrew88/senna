"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileSize
    target = ConfigFileTarget()
