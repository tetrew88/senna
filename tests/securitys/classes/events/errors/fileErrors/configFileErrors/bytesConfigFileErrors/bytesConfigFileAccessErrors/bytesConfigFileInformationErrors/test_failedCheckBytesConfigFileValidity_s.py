"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileValidity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileValidity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileValidity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileValidity
    target = BytesConfigFileTarget()
