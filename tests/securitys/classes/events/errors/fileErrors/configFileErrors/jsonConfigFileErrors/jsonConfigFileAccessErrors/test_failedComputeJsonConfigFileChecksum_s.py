"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedComputeJsonConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeJsonConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeJsonConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeJsonConfigFileChecksum
    target = JsonConfigFileTarget()
