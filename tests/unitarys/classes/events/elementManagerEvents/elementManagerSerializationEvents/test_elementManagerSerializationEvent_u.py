"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerSerializationEvents.elementManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerSerializationEvent
    target = ElementManagerTarget()
    mothers = (ClassSerializationEvent, ElementManagerEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementManagerSerializationEvent",
        "event": "element manager serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager serialization event",
        "classDescription": "class contained all basic information/functinality of an element manager serialization event"
    }