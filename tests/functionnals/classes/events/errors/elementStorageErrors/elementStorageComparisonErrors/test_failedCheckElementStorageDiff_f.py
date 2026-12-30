"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.failedCheckElementStorageDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckElementStorageDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckElementStorageDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckElementStorageDiff
    target = ElementStorageTarget()