"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileReadability
    target = BytesConfigFileTarget()
