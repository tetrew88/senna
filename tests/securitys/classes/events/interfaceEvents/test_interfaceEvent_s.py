"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceEvent
    target = InterfaceTarget()
