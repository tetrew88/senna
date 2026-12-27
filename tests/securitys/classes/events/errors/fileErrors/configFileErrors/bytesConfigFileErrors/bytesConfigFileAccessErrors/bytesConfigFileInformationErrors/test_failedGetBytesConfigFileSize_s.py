"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileSize
    target = BytesConfigFileTarget()
