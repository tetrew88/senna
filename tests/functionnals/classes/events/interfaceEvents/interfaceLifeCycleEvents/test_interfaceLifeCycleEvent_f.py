"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceLifeCycleEvent
    target = InterfaceTarget()
