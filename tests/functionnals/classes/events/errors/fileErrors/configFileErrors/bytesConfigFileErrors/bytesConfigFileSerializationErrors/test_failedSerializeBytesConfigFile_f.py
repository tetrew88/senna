"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.failedSerializeBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeBytesConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeBytesConfigFile
    target = BytesConfigFileTarget()
