"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedUpdateConfigFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFileTags
    target = ConfigFileTarget()
