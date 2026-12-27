"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.failedUpdateJsonConfigFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFileTags
    target = JsonConfigFileTarget()
