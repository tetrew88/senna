"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFileSourceName
    target = ConfigFileTarget()
