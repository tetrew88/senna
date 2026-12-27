"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileDirectory
    target = BytesConfigFileTarget()
