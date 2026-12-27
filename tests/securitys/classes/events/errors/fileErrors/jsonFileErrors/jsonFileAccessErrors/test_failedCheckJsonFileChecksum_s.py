"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedCheckJsonFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileChecksum
    target = JsonFileTarget()
