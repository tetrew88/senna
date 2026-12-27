"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileKeys
    target = BytesConfigFileTarget()
