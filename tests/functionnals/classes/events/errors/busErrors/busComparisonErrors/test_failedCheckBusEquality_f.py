"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.failedCheckBusEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBusEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBusEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBusEquality
    target = BusTarget()
