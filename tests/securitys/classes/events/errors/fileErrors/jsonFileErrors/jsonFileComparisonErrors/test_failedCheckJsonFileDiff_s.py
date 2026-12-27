"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.failedCheckJsonFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileDiff
    target = JsonFileTarget()
