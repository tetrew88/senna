"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedComputeFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeFileChecksum
    target = FileTarget()
