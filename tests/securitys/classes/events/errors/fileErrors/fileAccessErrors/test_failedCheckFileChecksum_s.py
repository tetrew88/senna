"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedCheckFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileChecksum
    target = FileTarget()
