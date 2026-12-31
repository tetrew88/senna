"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerLifeCycleEvent
    target = ElementManagerTarget()