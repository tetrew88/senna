"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceDeserialized
    target = InterfaceTarget()
    mothers = (InterfaceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "interfaceSerializationEvent",
        "event": "interface deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface deserialized event",
        "classDescription": "class contained all basic information/functinality of an interface deserialized event"
    }
