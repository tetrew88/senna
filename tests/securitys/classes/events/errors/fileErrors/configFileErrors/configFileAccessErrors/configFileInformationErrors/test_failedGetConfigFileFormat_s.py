"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileFormat import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileFormat_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileFormat

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileFormat
    target = ConfigFileTarget()
