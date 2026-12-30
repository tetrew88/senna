"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileSerializationEvents.domicileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileSerializationEvent
    target = DomicileTarget()
    mothers = (ClassSerializationEvent, DomicileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileSerializationEvent",
        "event": "domicile serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile serialization event",
        "classDescription": "class contained all basic information/functinality of a domicile serialization event"
    }