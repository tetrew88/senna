"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileSerializationEvents.domicileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileDeserialized
    target = DomicileTarget()
    mothers = (DomicileSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileSerializationEvent",
        "event": "domicile deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile deserialized event",
        "classDescription": "class contained all basic information/functinality of a domicile deserialized event"
    }