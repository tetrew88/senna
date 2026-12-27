"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.failedCheckEventDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEventDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEventDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEventDiff
    target = EventTarget()
