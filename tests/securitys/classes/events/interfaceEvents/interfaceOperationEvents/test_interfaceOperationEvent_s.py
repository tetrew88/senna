"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceOperationEvent
    target = InterfaceTarget()
