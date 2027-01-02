"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceComparisonEvent
    target = InterfaceTarget()
