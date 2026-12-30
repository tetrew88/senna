"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileComparisonEvent
    target = DomicileTarget()