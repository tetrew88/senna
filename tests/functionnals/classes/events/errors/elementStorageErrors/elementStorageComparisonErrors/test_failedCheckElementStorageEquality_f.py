"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.failedCheckElementStorageEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckElementStorageEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckElementStorageEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckElementStorageEquality
    target = ElementStorageTarget()