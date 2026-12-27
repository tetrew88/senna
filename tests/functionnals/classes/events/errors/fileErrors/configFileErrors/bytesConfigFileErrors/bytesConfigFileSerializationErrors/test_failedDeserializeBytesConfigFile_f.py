"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.failedDeserializeBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeBytesConfigFile
    target = BytesConfigFileTarget()
