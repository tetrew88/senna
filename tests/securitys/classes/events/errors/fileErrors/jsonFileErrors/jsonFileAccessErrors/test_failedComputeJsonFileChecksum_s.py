"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedComputeJsonFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeJsonFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeJsonFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeJsonFileChecksum
    target = JsonFileTarget()
