"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.failedCheckEventEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEventEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEventEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEventEquality
    target = EventTarget()
