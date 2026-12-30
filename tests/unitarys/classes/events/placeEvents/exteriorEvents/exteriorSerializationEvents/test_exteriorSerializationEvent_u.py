"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorSerializationEvent
    target = ExteriorTarget()
    mothers = (PlaceSerializationEvent, ExteriorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "exteriorSerializationEvent",
        "event": "exterior serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior serialization event",
        "classDescription": "class contained all basic information/functinality of an exterior serialization event"
    }