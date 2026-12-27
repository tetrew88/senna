"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedComputeConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeConfigFileChecksum
    target = ConfigFileTarget()
