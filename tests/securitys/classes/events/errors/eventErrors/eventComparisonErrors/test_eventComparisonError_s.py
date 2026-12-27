"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.eventComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventComparisonError
    target = EventTarget()
