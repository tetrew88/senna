"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileCreationDatetime
    target = ConfigFileTarget()
