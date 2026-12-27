"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.failedCheckEventEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEventEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEventEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEventEquality
    target = EventTarget()
