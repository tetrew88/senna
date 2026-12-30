"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileComparisonEvent
    target = DomicileTarget()