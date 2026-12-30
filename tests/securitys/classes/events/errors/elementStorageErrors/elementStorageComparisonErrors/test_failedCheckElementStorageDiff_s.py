"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.failedCheckElementStorageDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckElementStorageDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckElementStorageDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckElementStorageDiff
    target = ElementStorageTarget()