"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileModificationDatetime
    target = BytesConfigFileTarget()
