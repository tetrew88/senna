"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerComparisonEvent
    target = ElementManagerTarget()