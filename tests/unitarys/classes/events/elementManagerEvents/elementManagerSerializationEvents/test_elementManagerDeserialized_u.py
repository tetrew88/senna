"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerSerializationEvents.elementManagerDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerDeserialized
    target = ElementManagerTarget()
    mothers = (ElementManagerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementManagerSerializationEvent",
        "event": "element manager deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager deserialized event",
        "classDescription": "class contained all basic information/functinality of an element manager deserialized event"
    }