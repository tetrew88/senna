"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFileDescription
    target = ConfigFileTarget()
