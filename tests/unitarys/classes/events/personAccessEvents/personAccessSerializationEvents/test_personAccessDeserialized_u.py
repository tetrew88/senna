"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessDeserialized
    target = PersonAccessTarget()
    mothers = (PersonAccessSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAccessSerializationEvent",
        "event": "person access deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access deserialized event",
        "classDescription": "class contained all basic information/functinality of a person access deserialized event"
    }
