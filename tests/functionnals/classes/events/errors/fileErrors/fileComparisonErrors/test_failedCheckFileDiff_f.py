"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.failedCheckFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckFileDiff
    target = FileTarget()
