"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesConfigFileExtraData
    target = BytesConfigFileTarget()
