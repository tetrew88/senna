"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceSerializationEvent
    target = InterfaceTarget()
