"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFilePermissions
    target = ConfigFileTarget()
