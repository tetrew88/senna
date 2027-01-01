"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.failedCheckBusDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBusDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBusDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBusDiff
    target = BusTarget()
