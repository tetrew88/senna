"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedUpdateBytesConfigFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesConfigFileTags
    target = BytesConfigFileTarget()
