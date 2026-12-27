"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedUpdateBytesConfigFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFileTags
    target = BytesConfigFileTarget()
