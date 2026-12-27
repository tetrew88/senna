"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileCreationDatetime
    target = BytesConfigFileTarget()
