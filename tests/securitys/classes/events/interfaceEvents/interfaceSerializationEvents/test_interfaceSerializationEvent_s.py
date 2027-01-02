"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceSerializationEvent
    target = InterfaceTarget()
