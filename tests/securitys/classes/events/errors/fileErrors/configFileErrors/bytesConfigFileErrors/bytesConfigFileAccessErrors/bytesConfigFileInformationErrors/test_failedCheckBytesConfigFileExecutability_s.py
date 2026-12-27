"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileExecutability
    target = BytesConfigFileTarget()
