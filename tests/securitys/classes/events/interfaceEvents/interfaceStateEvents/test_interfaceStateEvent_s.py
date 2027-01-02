"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceStateEvent
    target = InterfaceTarget()
