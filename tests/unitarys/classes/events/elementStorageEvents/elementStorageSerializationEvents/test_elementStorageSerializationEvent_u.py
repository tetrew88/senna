"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageSerializationEvent
    target = ElementStorageTarget()
    mothers = (ClassSerializationEvent, ElementStorageEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementStorageSerializationEvent",
        "event": "element storage serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage serialization event",
        "classDescription": "class contained all basic information/functinality of an element storage serialization event"
    }