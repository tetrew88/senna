"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileRealPath
    target = BytesConfigFileTarget()
