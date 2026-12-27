"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileExistence
    target = BytesConfigFileTarget()
