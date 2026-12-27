"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileAccessDatetime
    target = ConfigFileTarget()
