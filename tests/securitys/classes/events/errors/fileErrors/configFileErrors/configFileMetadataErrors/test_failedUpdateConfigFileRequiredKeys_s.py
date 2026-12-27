"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFileRequiredKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFileRequiredKeys
    target = ConfigFileTarget()
