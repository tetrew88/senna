"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFilePermissions
    target = JsonConfigFileTarget()
