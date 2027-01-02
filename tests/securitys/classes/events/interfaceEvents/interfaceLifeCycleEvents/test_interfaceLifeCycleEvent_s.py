"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceLifeCycleEvent
    target = InterfaceTarget()
