"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFileRequiredKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFileRequiredKeys
    target = BytesConfigFileTarget()
