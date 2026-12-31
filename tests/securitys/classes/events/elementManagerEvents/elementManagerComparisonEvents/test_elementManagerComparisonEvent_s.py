"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerComparisonEvent
    target = ElementManagerTarget()