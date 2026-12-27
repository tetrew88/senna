"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedCheckConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileChecksum
    target = ConfigFileTarget()
