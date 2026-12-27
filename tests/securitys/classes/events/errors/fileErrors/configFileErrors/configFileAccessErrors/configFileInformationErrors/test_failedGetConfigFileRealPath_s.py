"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileRealPath
    target = ConfigFileTarget()
