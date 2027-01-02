"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceSerialized
    target = InterfaceTarget()
    mothers = (InterfaceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "interfaceSerializationEvent",
        "event": "interface serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface serialized event",
        "classDescription": "class contained all basic information/functinality of an interface serialized event"
    }
