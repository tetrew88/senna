"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileDirectory
    target = ConfigFileTarget()
