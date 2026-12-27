"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.failedSerializeBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeBytesConfigFile
    target = BytesConfigFileTarget()
