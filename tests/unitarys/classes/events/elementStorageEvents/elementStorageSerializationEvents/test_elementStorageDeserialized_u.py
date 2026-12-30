"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageDeserialized
    target = ElementStorageTarget()
    mothers = (ElementStorageSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementStorageSerializationEvent",
        "event": "element storage deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage deserialized event",
        "classDescription": "class contained all basic information/functinality of an element storage deserialized event"
    }