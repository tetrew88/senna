"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.failedCheckFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileDiff
    target = FileTarget()
