"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.failedCheckPersonDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonDiff
    target = PersonTarget()
