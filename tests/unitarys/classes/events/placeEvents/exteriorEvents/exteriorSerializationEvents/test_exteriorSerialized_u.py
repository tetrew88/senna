"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorSerialized
    target = ExteriorTarget()
    mothers = (PlaceSerialized, ExteriorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "exteriorSerializationEvent",
        "event": "exterior serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior serialized event",
        "classDescription": "class contained all basic information/functinality of an exterior serialized event"
    }