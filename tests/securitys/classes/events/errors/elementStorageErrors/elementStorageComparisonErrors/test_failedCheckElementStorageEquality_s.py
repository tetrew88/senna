"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.failedCheckElementStorageEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckElementStorageEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckElementStorageEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckElementStorageEquality
    target = ElementStorageTarget()