"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileAccessDatetime
    target = BytesConfigFileTarget()
