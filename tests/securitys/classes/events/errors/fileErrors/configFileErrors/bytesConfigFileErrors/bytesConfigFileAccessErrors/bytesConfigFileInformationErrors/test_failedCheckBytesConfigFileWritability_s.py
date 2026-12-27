"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileWritability
    target = BytesConfigFileTarget()
