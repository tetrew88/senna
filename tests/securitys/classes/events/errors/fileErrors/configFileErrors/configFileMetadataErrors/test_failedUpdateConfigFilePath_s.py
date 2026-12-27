"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFilePath
    target = ConfigFileTarget()
