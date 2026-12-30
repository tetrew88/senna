"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageSerialized
    target = ElementStorageTarget()
    mothers = (ElementStorageSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementStorageSerializationEvent",
        "event": "element storage serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage serialized event",
        "classDescription": "class contained all basic information/functinality of an element storage serialized event"
    }