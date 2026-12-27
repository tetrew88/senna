"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.eventComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventComparisonError
    target = EventTarget()
