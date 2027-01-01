"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.failedCheckBusEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBusEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBusEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBusEquality
    target = BusTarget()
