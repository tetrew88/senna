"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileSerializationEvents.domicileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileSerialized
    target = DomicileTarget()
    mothers = (DomicileSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileSerializationEvent",
        "event": "domicile serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile serialized event",
        "classDescription": "class contained all basic information/functinality of a domicile serialized event"
    }