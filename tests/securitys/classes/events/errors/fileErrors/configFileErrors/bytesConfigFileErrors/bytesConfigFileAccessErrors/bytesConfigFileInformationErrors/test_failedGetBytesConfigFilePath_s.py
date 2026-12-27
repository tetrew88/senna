"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFilePath
    target = BytesConfigFileTarget()
