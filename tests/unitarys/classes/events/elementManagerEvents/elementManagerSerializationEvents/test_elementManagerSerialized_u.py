"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerSerializationEvents.elementManagerSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerSerialized
    target = ElementManagerTarget()
    mothers = (ElementManagerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementManagerSerializationEvent",
        "event": "element manager serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager serialized event",
        "classDescription": "class contained all basic information/functinality of an element manager serialized event"
    }