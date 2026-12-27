"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.failedDeserializeBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeBytesConfigFile
    target = BytesConfigFileTarget()
