"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.failedCheckJsonFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonFileDiff
    target = JsonFileTarget()
