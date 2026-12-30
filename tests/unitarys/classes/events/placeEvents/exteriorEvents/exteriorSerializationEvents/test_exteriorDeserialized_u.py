"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorDeserialized
    target = ExteriorTarget()
    mothers = (PlaceDeserialized, ExteriorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "exteriorSerializationEvent",
        "event": "exterior deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior deserialized event",
        "classDescription": "class contained all basic information/functinality of an exterior deserialized event"
    }