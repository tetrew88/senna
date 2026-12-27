"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.failedCheckEventDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEventDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEventDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEventDiff
    target = EventTarget()
