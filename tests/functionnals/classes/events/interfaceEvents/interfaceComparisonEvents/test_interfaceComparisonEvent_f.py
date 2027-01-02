"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceComparisonEvent
    target = InterfaceTarget()
