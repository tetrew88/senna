"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceSerializationEvent
    target = InterfaceTarget()
    mothers = (ClassSerializationEvent, InterfaceEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "interfaceSerializationEvent",
        "event": "interface serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface serialization event",
        "classDescription": "class contained all basic information/functinality of an interface serialization event"
    }
