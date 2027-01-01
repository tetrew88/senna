"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.failedCheckBusDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBusDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBusDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBusDiff
    target = BusTarget()
