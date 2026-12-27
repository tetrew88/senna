"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFileExtraData
    target = ConfigFileTarget()
