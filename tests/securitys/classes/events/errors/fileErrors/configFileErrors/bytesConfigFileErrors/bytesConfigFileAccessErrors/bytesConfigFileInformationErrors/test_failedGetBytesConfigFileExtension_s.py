"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileExtension
    target = BytesConfigFileTarget()
